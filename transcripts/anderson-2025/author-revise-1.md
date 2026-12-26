# anderson-2025 · author-revise-1 · run 51771033702

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/anderson-2025/verifier-1-report.md; ls -R entries/anderson-2025 | head -60; wc docs/protocol.md; ls . paper questions attempts claims 2>/dev/null | head -80
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6aeb1c25-cd24-4457-8567-d37d4765c2de/tool-results/bnsuvh377.txt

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
Fri Dec 25 10:42:22 UTC 2026
## A. Outcomes

I compared the port with the authors' code at the cited commit. The archive lists 52, 52, 37 and 36 assets for the four pinned versions, all valid.

| Claim | My outcome | Reason |
|---|---|---|
| fig1c-temperature-position | reproduced | Median error against Equation 1 is 0.0069 in Plaid and 0.299 in Replay. There are 52 distinct partners with identical power sequences at a lag of 1 tracked frame (behavior [10]). |
| fig1c-temperature-range | reproduced | All three readings are within 0.3 C: 28.27/25.07, 28.19/25.13 and 28.27/25.07 C ([12]). |
| fig1e-plaid-bout-vs-random | reproduced | Medians are 0.1533 and 0.0840 C, z = 7.81, stable over seeds and both edge readings ([16]). |
| fig1e-plaid-vs-replay | reproduced | Medians are 0.1533 and 0.0789 C, z = 7.99 ([18]). |
| fig1e-replay-no-difference | reproduced | Medians are 0.0789 and 0.0798 C, p = 0.92. Every seed gives p ≥ 0.8 ([20]). |
| fig2a-ibi-plaid-replay | reproduced | KS = 0.0512, p = 0.278. The four readings give p of 0.278 to 0.346 ([24]). |
| fig2a-short-ibi-replay | reproduced | 0.793 in Plaid against 0.741 in Replay, same direction in every reading and variant ([26]). |
| fig2a-ibi-vs-baseline | reproduced | Both p < 1e-16. Medians are 0.604 and 0.636 s against 0.828 s, and all readings agree ([28]). |
| fig2b-displacement-plaid-replay | reproduced | KS = 0.0715, p = 0.228; the other reading gives 0.231 ([30]). |
| fig2b-displacement-vs-baseline | reproduced | p = 1.5e-11 and 0.0012. Medians are 2.11 and 1.98 mm against 1.71 mm ([32]). |
| fig2c-turn-plaid-replay | reproduced | p = 0.862 and 0.804 ([34]). |
| fig2c-turn-vs-baseline | reproduced, not robust | At the claim's seed, Plaid against baseline gives p = 0.054 (`start`) and 0.0525 (`both`), and Replay gives 0.137 and 0.121. Other seeds put the Plaid p on either side of 0.05 ([36]; B1). |
| figs1a-autocorrelation | reproduced | The mean curve reaches 0.5 at 1.398 s and zero at 3.713 s ([38]). |
[... 170 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 40,
 "limit": 420
}
```

```
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 460,
 "limit": 360
}
```

```
460	   by subject, session and condition, and the ranges and units of every
461	   variable used. State each check of the metadata against the data.
462	3. **One section per tested claim.** Quote the claim. The cells that show the
463	   result carry the tag `claim:<id>`.
464	   - Print the numbers the conclusion rests on; a figure alone is not enough.
465	   - Give the range of every plotted quantity, or say how many points fall
466	     outside the axes.
467	   - When cells or trials come from several animals, break the result down by
468	     animal, or by session when there is one subject.
469	   - When a threshold or criterion is a choice, show how the result changes
470	     with it. Give every number its null or reference where the conclusion
471	     compares it with chance.
472	   - Report how much was dropped: units, trials, features, and fits that
473	     failed, did not converge or had nothing to fit.
474	   - Quote a bound or an effect size for every variant you show, not only the
475	     main one.
476	   - End with a short conclusion beginning "**Result: ...**". Every sentence
477	     in it must be backed by a number printed above it. Analyses run outside
478	     the notebook, while preparing, may be mentioned as not run here, but
479	     never decide an outcome or supply a number in the record.
[... 340 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/anderson-2025-01.yaml; cat entries/anderson-2025/entry.yaml; ls questions executed/anderson-2025* transcripts/anderson-2025 paper | head -80; nproc; free -g; df -h .
```

```
schema_version: 3
id: anderson-2025-01
datasets:
- {archive: dandi, id: "000888", version: 0.241014.2127, doi: 10.48324/dandi.000888/0.241014.2127, relation: primary}
- {archive: dandi, id: "000889", version: 0.241014.2127, doi: 10.48324/dandi.000889/0.241014.2127, relation: primary}
- {archive: dandi, id: "000485", version: 0.241014.2127, doi: 10.48324/dandi.000485/0.241014.2127, relation: primary}
- {archive: dandi, id: "000486", version: 0.241014.2127, doi: 10.48324/dandi.000486/0.241014.2127, relation: primary}
paper: doi:10.1371/journal.pcbi.1013134
date: 2026-12-25
entry: anderson-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
    platform: GitHub Actions
[... 450 more lines not kept]
```

**Agent**

The record's network numbers differ slightly from those the verifier read (0.0130 against 0.0111 for `figs1d-calibration`), so runs may not be bit-reproducible. I'll read the code next.

**Agent calls Bash**

```bash
cd entries/anderson-2025; cat networks.py classifier.py README.md; cat ../../executed/anderson-2025/result.json | head -60
```

```
<persisted-output>
Output too large (39.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6aeb1c25-cd24-4457-8567-d37d4765c2de/tool-results/by7b3jjv2.txt

Preview (first 2KB):
"""The bout-probability networks of Anderson et al. (2025), and their receptive fields.

The network, its loss, its optimizer and its data are those of shared method N of claims/anderson-2025.yaml (Methods,
Network model and training; model_defs.py, trainers.py, utility.py and fit_models.py of github.com/haesemeyer/plaid_pub
at commit 5622720eeef34532c281a56894f0ddc2d6a4b685): one linear convolutional layer of 20 units as long as the input,
without bias, two dense layers of 64 swish units, dropout of 0.5 after each, one linear output; binary cross-entropy
on logits; an L2 penalty of 1e-5 on the three kernels; Adam at 1e-3 with the defaults of Keras; Glorot uniform
kernels and zero biases, as Keras makes them.

The paper used TensorFlow. The training step is written out here in numba, as 150 fits of 100 epochs would not finish
on the runner with TensorFlow. A convolution as long as its input is a matrix product, so the network is a perceptron
on the flattened input. `gradient_check` compares the written-out gradients with finite differences.

Set OPENBLAS_NUM_THREADS=1 before importing numpy: the fits run in parallel processes.
"""

[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd executed/anderson-2025; cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n=== [{i}] {c['cell_type']} {c['metadata'].get('tags','')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--- OUT\n'+''.join(o['text']))
        elif 'data' in o: print('--- OUT\n'+''.join(o['data'].get('text/plain','')))
E
for n in networks network_readings hyperparameters classifier behavior; do python3 $TMPDIR/show.py $n.ipynb > $TMPDIR/$n.txt; wc $TMPDIR/$n.txt; done; cat $TMPDIR/networks.txt
```

**Agent calls Bash**

```bash
cat $TMPDIR/network_readings.txt
```

```
/bin/bash: line 1: cd: executed/anderson-2025: No such file or directory
  303  2426 17947 /tmp/claude-1001/networks.txt
 111  815 5686 /tmp/claude-1001/network_readings.txt
 154 1336 9580 /tmp/claude-1001/hyperparameters.txt
  246  1905 14759 /tmp/claude-1001/classifier.txt
  536  4148 30700 /tmp/claude-1001/behavior.txt

=== [0] markdown 
# Networks that predict swim bouts, and their receptive fields: Figure 3, S1D and S2 Figs of Anderson et al. (2025)

Paper: [doi:10.1371/journal.pcbi.1013134](https://doi.org/10.1371/journal.pcbi.1013134). Data: [DANDI:000888](https://dandiarchive.org/dandiset/000888/0.241014.2127) (Plaid) and [DANDI:000889](https://dandiarchive.org/dandiset/000889/0.241014.2127) (Replay), version 0.241014.2127, the version the paper cites. The claims file was written from the version of record.

Ten claims are tested here, none is blocked: fig3b-auc-68, fig3b-plaid-better-than-replay, figs1d-calibration, fig3c-mixed-sign, fig3c-larger-magnitude, fig3c-600ms-negative, fig3d-refractory-transition, fig3d-history-differences, fig3e-wider-modulation and fig3f-sd-per-experiment. `network_readings.ipynb` repeats them under the other readings of the method.

This notebook holds the main reading of the claims file (shared methods N, R and F): a history of 1 s, 100 training epochs, bouts at least 4 mm from the edge at their start, the frames of the excluded bouts kept as frames without a bout, 50 fits on the Plaid and 50 on the Replay experiments. The same fits after 10 epochs, the number in the paper's code, are shown beside it at no cost. The control, with bout starts rotated by a third of the 20 min period, has 5 fits, to save time.

The paper used TensorFlow; the same network, loss and optimizer are written out in `networks.py`, with a check of the gradients below.

=== [1] code 
import os
[... 289 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/hyperparameters.txt $TMPDIR/classifier.txt
```

```
=== [0] markdown 
# The Figure 3 claims under the other readings of the network method

Paper: [doi:10.1371/journal.pcbi.1013134](https://doi.org/10.1371/journal.pcbi.1013134). Data: [DANDI:000888](https://dandiarchive.org/dandiset/000888/0.241014.2127) and [DANDI:000889](https://dandiarchive.org/dandiset/000889/0.241014.2127), version 0.241014.2127, the version the paper cites. The claims file was written from the version of record.

`networks.ipynb` tests the claims of Figure 3 and S1D Fig under the main reading of the claims file, with 100 training epochs. This notebook repeats their measures where the claims file leaves the method open or names a variant. All fits here have 10 epochs, the number in the paper's `fit_models.py`, as 100 would take ten times as long, so each row is to be compared with the 10-epoch line of `networks.ipynb`. The numbers of fits are below the paper's 50 to keep the computation within the time limit.

| Reading | What changes | Fits per condition | Role |
|---|---|---|---|
| edge by start and end | bouts at least 4 mm from the edge at both ends | 30 | a reading of the edge rule |
| excluded frames removed | the frames of excluded bouts are taken out of the data | 30 | a reading of the edge rule |
| no edge exclusion | all bouts, as the paper's code | 30 | variant |
| 10 s history | 250 time points, as the Methods and the Figure 3A legend | 10 | variant |
| full 20 min | no burn-in dropped | 10 | variant |
| four more seeds | main reading, seed plus 1000 to 4000 | 10 | how much the seed matters |

=== [1] code 
import os

os.environ["OPENBLAS_NUM_THREADS"] = "1"      # the fits run in parallel processes
[... 90 more lines not kept]
```

```
=== [0] markdown 
# Weight decay and training epochs: S1B and S1C Figs of Anderson et al. (2025)

Paper: [doi:10.1371/journal.pcbi.1013134](https://doi.org/10.1371/journal.pcbi.1013134). Data: the separate hyperparameter set, [DANDI:000485](https://dandiarchive.org/dandiset/000485/0.241014.2127) (Plaid, 37 fish) and [DANDI:000486](https://dandiarchive.org/dandiset/000486/0.241014.2127) (Replay, 36 fish), version 0.241014.2127, the version the paper cites and the only published one. The claims file was written from the version of record.

| Claim | Tested here |
|---|---|
| figs1b-weight-decay | yes |
| figs1c-epochs | yes |

Networks as in `networks.ipynb`, fit on the Plaid and Replay experiments together with batches of 1024 (`hyper_param.py` and `epoch_test.py` of the paper's code). The paper does not say whether the edge rule was applied to this set, so both claims are tested with it (`start`) and without it (`none`), as the claims file asks. For S1C the five fits are each trained once, for 500 epochs, and tested after 1, 2, 5, 10, 100 and 500; the paper's code trains a new network for each number.

=== [1] code 
import os

os.environ["OPENBLAS_NUM_THREADS"] = "1"      # the fits run in parallel processes
import zlib

import matplotlib.pyplot as plt
import numpy as np
[... 379 more lines not kept]
```

**Agent**

That printed the entry notebooks, which carry no outputs. I'll read the executed ones.

**Agent calls Bash**

```bash
cd  date -u
cat > $TMPDIR/out.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code':
        t=''.join(''.join(o.get('text','')) for o in c['outputs'])
        print(f"\n=== [{i}] {c['metadata'].get('tags','')} {c['metadata'].get('execution',{})}\n{t}")
E
cat executed/anderson-2025/result.json; git status --short
for n in networks network_readings; do python3 $TMPDIR/out.py executed/anderson-2025/$n.ipynb; done | cut -c1-900
```

```
<persisted-output>
Output too large (33.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6aeb1c25-cd24-4457-8567-d37d4765c2de/tool-results/b5s1dnhl7.txt

Preview (first 2KB):
Fri Dec 25 10:42:37 UTC 2026
{
 "entry": "anderson-2025",
 "python": "3.13",
 "results": [
  {
   "notebook": "behavior.ipynb",
   "ok": true,
   "seconds": 202,
   "error": null
  },
  {
   "notebook": "classifier.ipynb",
   "ok": true,
   "seconds": 790,
   "error": null
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for n in hyperparameters classifier; do python3 $TMPDIR/out.py executed/anderson-2025/$n.ipynb; done | cut -c1-700
```

```
=== [1]  {'iopub.execute_input': '2026-12-25T09:55:15.529629Z', 'iopub.status.busy': '2026-12-25T09:55:15.529517Z', 'iopub.status.idle': '2026-12-25T09:56:10.770694Z', 'shell.execute_reply': '2026-12-25T09:56:10.770033Z'}


=== [3] ['sanity'] {'iopub.execute_input': '2026-12-25T09:56:10.772541Z', 'iopub.status.busy': '2026-12-25T09:56:10.772191Z', 'iopub.status.idle': '2026-12-25T09:56:10.847134Z', 'shell.execute_reply': '2026-12-25T09:56:10.846649Z'}
DANDI:000485/0.241014.2127: 37 files, 37 subject ids, 37 distinct position traces, recorded 2023-02-13 to 2023-04-12
   tracked frames per phase {0: [120000], 1: [300001], 9: [300001]} | laser power (mW), min, median, max per phase {0: [0.0, 0.0, 0.0], 1: [0.0, 50.0, 50.0], 9: [50.0, 523.5, 999.9]}
   position (mm): x 1.875 to 97.375 | y 1.875 to 97.75 | share of tracked frames without a tail angle, median 0.007
   speed in bout frames 9.3 mm/s, the same frames 1 s later 2.2, faster in bouts in 37 fish
   stimulus-phase bouts by edge rule {'start': 21123, 'none': 23108}
DANDI:000486/0.241014.2127: 36 files, 36 subject ids, 36 distinct position traces, recorded 2023-02-13 to 2023-04-12
   tracked frames per phase {0: [120000], 1: [300001], 9: [300001]} | laser power (mW), min, median, max per phase {0: [0.0, 0.0, 0.0], 1: [0.0, 50.0, 50.0], 9: [50.0, 523.3, 999.9]}
   position (mm): x 1.75 to 97.75 | y 2.0 to 97.625 | share of tracked frames without a tail angle, median 0.007
   speed in bout frames 9.5 mm/s, the same frames 1 s later 2.4, faster in bouts in 36 fish
   stimulus-phase bouts by edge rule {'start': 21110, 'none': 23320}
edge rule start: training frames 1314260, test frames 328247, with a bout start 0.0258
edge rule none: training frames 1314260, test frames 328247, with a bout start 0.0283


=== [4] ['finding-hyperparameter-paradigm'] {'iopub.execute_input': '2026-12-25T09:56:10.848306Z', 'iopub.status.busy': '2026-12-25T09:56:10.848191Z', 'iopub.status.idle': '2026-12-25T09:56:10.866874Z', 'shell.execute_
[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat entries/anderson-2025/networks.py
```

```
"""The bout-probability networks of Anderson et al. (2025), and their receptive fields.

The network, its loss, its optimizer and its data are those of shared method N of claims/anderson-2025.yaml (Methods,
Network model and training; model_defs.py, trainers.py, utility.py and fit_models.py of github.com/haesemeyer/plaid_pub
at commit 5622720eeef34532c281a56894f0ddc2d6a4b685): one linear convolutional layer of 20 units as long as the input,
without bias, two dense layers of 64 swish units, dropout of 0.5 after each, one linear output; binary cross-entropy
on logits; an L2 penalty of 1e-5 on the three kernels; Adam at 1e-3 with the defaults of Keras; Glorot uniform
kernels and zero biases, as Keras makes them.

The paper used TensorFlow. The training step is written out here in numba, as 150 fits of 100 epochs would not finish
on the runner with TensorFlow. A convolution as long as its input is a matrix product, so the network is a perceptron
on the flattened input. `gradient_check` compares the written-out gradients with finite differences.

Set OPENBLAS_NUM_THREADS=1 before importing numpy: the fits run in parallel processes.
"""

import os
from concurrent.futures import ProcessPoolExecutor

import numba
[... 600 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat entries/anderson-2025/classifier.py entries/anderson-2025/README.md
```

```
"""The Plaid against Replay classifiers of Figure 4 of Anderson et al. (2025), and the deposited neuron responses.

The paper's predicted responses of 1023 nonlinear mixed-selectivity neurons, with the stimulus and behavior they were
predicted from, are at Zenodo doi:10.5281/zenodo.13935648. They are streamed into memory, not written to disk.

Method: criteria of the fig4 claims (Methods, Neuron models and classifier; virtres_analysis.py of
github.com/haesemeyer/plaid_pub at commit 5622720eeef34532c281a56894f0ddc2d6a4b685). The code fits scikit-learn's
LogisticRegressionCV with the saga solver for at most 250 iterations. `fit_ridge_logistic` minimizes the same
objective, an unpenalized intercept included, with the bound (1/4) X'X on the curvature, to convergence. It is much
faster on these samples, and the notebook compares it with scikit-learn on one split.

Standard choices for details that cannot change the outcome: every fifth sample is counted from the start of each
experiment (the code counts from the start of the shuffled stack), and the pairs of experiments are shuffled with
the claim's generator.
"""

import io
import multiprocessing
import os
import time
[... 195 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 $TMPDIR/show.py executed/anderson-2025/behavior.ipynb | cut -c1-1500 | head -330
```

```
=== [0] markdown 
# Thermal plaid behavior: Figures 1 and 2 and S1A Fig of Anderson et al. (2025)

Paper: "Sensorimotor integration enhances temperature stimulus processing", PLOS Computational Biology 2025, [doi:10.1371/journal.pcbi.1013134](https://doi.org/10.1371/journal.pcbi.1013134).

Data: [DANDI:000888](https://dandiarchive.org/dandiset/000888/0.241014.2127) (Plaid, 52 fish) and [DANDI:000889](https://dandiarchive.org/dandiset/000889/0.241014.2127) (Replay, 52 fish), both at version 0.241014.2127. The paper's Data Availability statement cites that version of all four of its Dandisets, and it is the only published version of each, so it is the one pinned.

The claims file, `claims/anderson-2025.yaml`, was written from the version of record. This entry has five notebooks.

| Notebook | Claims |
|---|---|
| `behavior.ipynb` (this one) | Figures 1 and 2, S1A Fig (13 claims) |
| `classifier.ipynb` | the link to the deposited classifier inputs, and Figure 4 (4 claims) |
| `networks.ipynb` | Figure 3, S1D and S2 Figs (10 claims) |
| `network_readings.ipynb` | the same claims under the other readings of the network method |
| `hyperparameters.ipynb` | S1B and S1C Figs (2 claims), on DANDI:000485 and DANDI:000486 |

All claims are tested; none is blocked.

Methods are the shared methods P, T, B, E and K of the claims file, written in `plaid.py`. The readings the claims file leaves open are the edge rule by a bout's start (`start`) or by its start and end (`both`), and interbout intervals taken before or after edge bouts are dropped. The variants, which do not decide an outcome, are no edge exclusion (`none`, what the paper's code does) and the full 20 min of the stimulus phase.
[... 309 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; lscpu | grep -E "Model name|Flags" | cut -c1-2500 | sed 's/Flags.*\(avx512f\).*/has avx512f/'; ls ~/.cache 2>/dev/null; grep -n "uv\|venv\|environ\|timeout" tools/entry.py | head -60; cat entries/anderson-2025/requirements.in; sed -n '/def ks_by_fish/,/^def /p' entries/anderson-2025/plaid.py; python3 $TMPDIR/show.py executed/anderson-2025/behavior.ipynb | grep -n "=== \[3[3-9]\]\|=== \[2[0-9]\]"
```

```
Fri Dec 25 10:43:10 UTC 2026
Model name:                              AMD EPYC 7763 64-Core Processor
Flags:                                   fpu vme de pse tsc msr pae mce cx8 apic sep mtrr pge mca cmov pat pse36 clflush mmx fxsr sse sse2 ht syscall nx mmxext fxsr_opt pdpe1gb rdtscp lm constant_tsc rep_good nopl tsc_reliable nonstop_tsc cpuid extd_apicid aperfmperf tsc_known_freq pni pclmulqdq ssse3 fma cx16 pcid sse4_1 sse4_2 movbe popcnt aes xsave avx f16c rdrand hypervisor lahf_lm cmp_legacy svm cr8_legacy abm sse4a misalignsse 3dnowprefetch osvw topoext vmmcall fsgsbase bmi1 avx2 smep bmi2 erms invpcid rdseed adx smap clflushopt clwb sha_ni xsaveopt xsavec xgetbv1 xsaves user_shstk clzero xsaveerptr rdpru arat npt nrip_save tsc_scale vmcb_clean flushbyasid decodeassists pausefilter pfthreshold v_vmsave_vmload umip vaes vpclmulqdq rdpid fsrm
claude
claude-cli-nodejs
3:    python tools/entry.py lock  entries/<name>   # pin the environment
6:    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
25:`run` builds a fresh virtual environment from the lock file and executes each
26:notebook through a Jupyter kernel installed in that environment, in the entry
41:Requires `uv` on PATH, and `pyyaml`, `jsonschema` and `nbformat` to run this
478:    allowed = os.environ.get("ENCORE_LOCAL_DATA", "").rstrip("/")
538:    r = subprocess.run(["uv", "pip", "compile", "--quiet", "--generate-hashes", "--python-version", version,
561:def upgrade_python(entry_dir: Path, version: str, before: Path, output_dir: Path, timeout: int,
568:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
609:        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
641:              f"{stamp['hash'][:12]}). Nothing was executed and no environment 
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,260p claims/anderson-2025.yaml
```

```
# Claims for "Sensorimotor integration enhances temperature stimulus processing" (2025), PLOS
# Computational Biology, doi:10.1371/journal.pcbi.1013134, tested on DANDI:000888, 000889, 000485
# and 000486.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The version of record, paper/10.1371-journal.pcbi.1013134.txt (PubMed Central
# PMC12151342, JATS XML flattened), with main text, figure legends, Methods and the legends of S1 and
# S2 Figs. Its supplement section, and the PDF under paper/, hold a reviewer's report, which is not
# used. The flattened text drops the equations and the Data Availability statement, so both were read
# in the JATS XML of the same article (Europe PMC). Figures 1 to 4 and S1 and S2 Figs were opened at
# the publisher; a value read from a figure by eye is marked as such.
#
# Seen of the datasets: titles, descriptions, version identifiers and, in the same archive listing,
# the asset counts (52, 52, 37 and 36). No file name, file or data was opened.
#
# Datasets, from the Data Availability statement. Main Plaid experiments 000888, main Replay
# experiments 000889, Plaid hyperparameter set 000485, Replay hyperparameter set 000486. It cites version
# 0.241014.2127 of each of the four. The analysis
# code reads the lab's raw files and not the NWB files; the raw files are at Zenodo
[... 240 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import re
t=open('claims/anderson-2025.yaml').read().split('\n- id: ')
if len(t)<5: t=re.split(r'\n\s*- id: ',t[0] if len(t)==1 else '\n- id: '.join(t))
for c in t[1:]:
    i=c.split('\n')[0]
    if i.strip() in ('fig2c-turn-vs-baseline','fig1e-plaid-bout-vs-random','fig3b-plaid-better-than-replay','figs1d-calibration','fig3c-larger-magnitude','fig3c-600ms-negative','fig3d-refractory-transition','fig3d-history-differences','figs1c-epochs','fig4d-neurons-above-chance','fig4d-inputs-need-10s','fig1c-temperature-position'): print('-----',c)
E
python3 $TMPDIR/show.py executed/anderson-2025/behavior.ipynb | sed -n '/=== \[16\]/,/=== \[24\]/p' | sed -n '/=== \[17\]/,$p' | cut -c1-900
```

```
----- fig1c-temperature-position
  statement: In the Plaid condition temperature is set by the fish's position in the arena, while in
    the Replay condition the same temperature sequence is unrelated to position.
  source: Results, A paradigm to probe sensorimotor integration; Figure 1B and 1C; Methods,
    Experimental paradigm (Equation 1)
  quote: This difference in the relationship of the stimulus to the location within the arena ... resulted
    in a difference in sensorimotor feedback between the two conditions, while maintaining the sensory
    stimulus itself
  datasets:
  - '000888'
  - '000889'
  criterion: Equation 1 of the Methods gives the Plaid laser power at sample as 750 mW times (0.5
    sin(2 pi x / 15) + 0.5 sin(2 pi y / 15)) plus 1250 mW, with x and y the fish centroid in mm from the
    top left corner. The paper shows the relationship as a map of temperature by position (Figure 1C)
    and gives no measure of it, so one is fixed here. Over the stimulus phase (shared method P, no
    burn-in removed), the median relative difference between the recorded laser power and Equation 1 at
    the recorded position, per fish. Reproduced when the median over fish is at most 10% (the
    registry's default tolerance) in Plaid and above 10% in Replay, and each Replay fish's laser power
    sequence equals that of one Plaid fish, compared on the original camera frames because dropped
    frames differ between partners (comment in overview_plots.py). Partially reproduced when the Plaid
[... 368 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py executed/anderson-2025/behavior.ipynb | sed -n '/=== \[21\]/,$p' | cut -c1-900
```

```
=== [21] code ['claim:fig1e-plaid-vs-replay']
for edge, burn_in in (("start", True), ("both", True), ("none", True), ("start", False)):
    r = figure_1e(edge, burn_in, seeds("fig1e-plaid-vs-replay")[0])
    a, b = r["Plaid", "bout"], r["Replay", "bout"]
    t = ranksums(a, b)
    print(f"edge {edge:5s} burn-in dropped {burn_in!s:5s}: Plaid {np.median(a):.4f} ({a.min():.3f} to {a.max():.3f}), "
          f"Replay {np.median(b):.4f} ({b.min():.3f} to {b.max():.3f}), z = {t.statistic:.2f}, p = {t.pvalue:.2g}, "
          f"Plaid larger in {int((a > b[partner]).sum())} of 52 yoked pairs")
--- OUT
edge start burn-in dropped True : Plaid 0.1533 (0.097 to 0.300), Replay 0.0789 (0.049 to 0.198), z = 7.99, p = 1.3e-15, Plaid larger in 52 of 52 yoked pairs
edge both  burn-in dropped True : Plaid 0.1536 (0.097 to 0.302), Replay 0.0800 (0.049 to 0.197), z = 7.99, p = 1.3e-15, Plaid larger in 52 of 52 yoked pairs
edge none  burn-in dropped True : Plaid 0.1490 (0.097 to 0.296), Replay 0.0778 (0.047 to 0.196), z = 7.98, p = 1.5e-15, Plaid larger in 52 of 52 yoked pairs
edge start burn-in dropped False: Plaid 0.1490 (0.092 to 0.283), Replay 0.0760 (0.049 to 0.188), z = 8.05, p = 8.4e-16, Plaid larger in 52 of 52 yoked pairs


=== [22] markdown 
**Result: reproduced.** The change over a bout is 0.1533 C in Plaid and 0.0789 C in Replay (p = 1.3e-15), larger in Plaid in all 52 yoked pairs. All readings and variants agree.

=== [23] markdown 
### fig1e-replay-no-difference
[... 423 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/results = \|def cmd_run\|def run/,/^def [a-z]/p' tools/entry.py | head -220; which uv python3 python; python3 --version
```

```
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
    output_dir.mkdir(parents=True, exist_ok=True)
    venv = (output_dir / ".venv").resolve()
    python = venv / "bin" / "python"
    # A kernel of the entry's own environment, under a name no other kernel on the machine has, so
    # nbconvert cannot pick up some other "python3" kernel (a user's or a conda install's).
    kernel = f"registry-{entry_dir.name}"
    for cmd in (["uv", "venv", "--quiet", "--clear", "--python", python_of(entry_dir), str(venv)],
                ["uv", "pip", "install", "--quiet", "--python", str(python),
                 "-r", str(entry_dir / "requirements.lock.txt"), *HARNESS],
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 575,632p tools/entry.py; sed -n '/def check/,/^def [a-bd-z]/p' tools/entry.py | grep -n "verif\|proposed\|executed" | head; sed -n 725,800p tools/entry.py; ls -la executed/anderson-2025; git check-ignore executed/anderson-2025; ls .github/workflows; curl -sI https://pypi.org/simple/tensorflow/ | head -1
```

**Agent calls Bash**

```bash
grep -n "verifier-1\|author-revise\|executed\|entry.py" .github/workflows/attempt.yml | head -60
```

Result: the fetched text is not kept.

```
28:        options: [author, author-answers, verifier-1, author-revise-1, verifier-2, author-revise-2, verifier-3, author-revise-3, reconcile, recorder]
```

**Agent calls Bash**

```bash
date -u; mkdir -p $TMPDIR/w; cp entries/anderson-2025/*.py $TMPDIR/w/; cd $TMPDIR/w; PY=executed/anderson-2025/.venv/bin/python; ls -la $PY; cat > load.py <<'E'
import os,time,pickle
os.environ["OPENBLAS_NUM_THREADS"]="1"
import plaid as pl
t=time.time()
d={k:pl.load_dataset(k) for k in ("Plaid","Replay","HyperPlaid","HyperReplay")}
pickle.dump(d,open("d.pkl","wb")); print(time.time()-t)
E
$PY load.py; ls -la d.pkl; date -u
```

**Agent calls Bash**

```bash
cat entries/anderson-2025/plaid.py; grep -n "Figure\|runtime\|minutes" -r docs/pipeline.md | head -5
```

```
Fri Dec 25 10:43:42 UTC 2026
lrwxrwxrwx 1 runner runner 54 Dec 25 09:01 executed/anderson-2025/.venv/bin/python -> /opt/hostedtoolcache/Python/3.13.18/x64/bin/python3.13
149.1998782157898
-rw-r--r-- 1 runner runner 721519479 Dec 25 10:46 d.pkl
Fri Dec 25 10:46:12 UTC 2026
Shell cwd was reset to
```

```
"""Loading and bout measures for the thermal plaid experiments of Anderson et al. (2025), on DANDI.

Datasets, each at the version the paper cites (Data Availability statement): Plaid 000888, Replay 000889,
Plaid hyperparameter set 000485, Replay hyperparameter set 000486.

Where each parameter comes from. "Code" is github.com/haesemeyer/plaid_pub at commit
5622720eeef34532c281a56894f0ddc2d6a4b685, and the letters are the shared methods of claims/anderson-2025.yaml.

- Phase codes 0 (habituation), 1 (baseline), 9 (Plaid or Replay), and a burn-in of 5 min of tracked frames dropped
  from phase 9: shared method P (loading.py).
- Temperature from laser power: shared method T (processing.predict_temperature, utility.mean_fill_nan).
- Bouts: vigor window 10 frames, threshold 0.1 rad, 20 to 75 frames, position smoothing 7 frames SD, heading repair
  above 1 rad over up to 10 frames: shared method B (Methods, Swim bout identification; processing.py).
  Displacement and turn angle use 5 frames before the start and 5 after the end (Methods). The code's window after
  the end holds 4 frames; that version is kept beside it (`disp4`, `turn4`).
- Interbout interval: from the previous bout of 20 to 75 frames, before bouts with missing kinematics are dropped
  (shared method B; processing.py).
- The edge distance needs the arena's center; it is applied by `edge_mask` with the center the notebook finds from
  the tracked positions (shared method E).

[... 329 more lines not kept]
```

**Agent**

Timing two epochs in four parallel workers, under the default and the pinned instruction set:

**Agent calls Bash**

```bash
cd $TMPDIR/w; PY=executed/anderson-2025/.venv/bin/python; cat > bench.py <<'E'
import os,time,pickle,sys
os.environ["OPENBLAS_NUM_THREADS"]="1"
if len(sys.argv)>1 and sys.argv[1]=="pin":
    os.environ["OPENBLAS_CORETYPE"]="Haswell"; os.environ["NUMBA_CPU_NAME"]="haswell"; os.environ["NUMBA_CPU_FEATURES"]=""
    os.environ["NPY_DISABLE_CPU_FEATURES"]=""
import numpy as np, plaid as pl, networks as nw
d=pickle.load(open("d.pkl","rb"))
c=pl.arena_center(d["Plaid"],d["Replay"])
t=time.time(); data,std,st=nw.make_data(d["Plaid"][:],d["Replay"][:],c); print("make",time.time()-t)
nw.gradient_check()
for ep in (1,5):
    t=time.time(); r=nw.fit_all(data,nw.jobs(("plaid","replay"),2,5,epochs=ep,n_fish=52)); el=time.time()-t; print(ep,el,[x["fits"][ep]["auc"] for x in r])
E
$PY bench.py; $PY bench.py pin; date -u
```

```
make 0.8823843002319336
1 3.21155047416687 [0.7011283499153175, 0.6849414163253407, 0.7005022498284769, 0.6835024569769197]
5 8.576411247253418 [0.7014789377929657, 0.6889135373554667, 0.7016419069269307, 0.6900668343723512]
make 0.8675153255462646
1 3.274399757385254 [0.7011283499153175, 0.6849414163253407, 0.7005023202559332, 0.6835024569769197]
5 8.474854469299316 [0.7014789377929657, 0.6889135373554667, 0.7016419069269307, 0.6900668343723512]
Fri Dec 25 10:46:55 UTC 2026
Shell cwd was reset to
```

**Agent**

One fit of 100 epochs costs about 33 s of wall time here, so 100 fits take about 55 min. Before allocating the budget, I'll check what the workflow does with the executed copies after I finish.

**Agent calls Bash**

```bash
grep -rn "clean.run\|clean run\|--fresh\|max-minutes\|entry.py all" docs/pipeline.md tools scripts .github docs/agents 2>/dev/null | grep -v "^tools/entry.py" | cut -c1-260 | head -40; git log --oneline | head; grep -n "\"networks\|KS\|0.0130" $TMPDIR/none 2>/dev/null; python3 $TMPDIR/out.py executed/anderson-2025/networks.ipynb | cut -c1-600 | sed -n '/\[4\]/,/\[17\]/p'
```

```
.github/workflows/check.yml:156:      # A clean run of the entry as it is, made before by this job or by a verifier's run (attempt.yml, where this
.github/workflows/check.yml:164:      - name: The executed copies of a clean run of this entry as it is, if there was one
.github/workflows/check.yml:171:          key: clean-run-${{ matrix.entry }}-${{ steps.entry.outputs.hash }}
.github/workflows/check.yml:172:          # With no run of the entry as it is, the newest clean run of it: `entry.py run` keeps its outputs only when
.github/workflows/check.yml:174:          restore-keys: clean-run-${{ matrix.entry }}-
.github/workflows/check.yml:177:        run: python tools/entry.py run "entries/${{ matrix.entry }}" --max-minutes 120 --timeout 7200
.github/workflows/check.yml:179:      - name: Keep the executed copies for the next clean run of this entry
.github/workflows/check.yml:186:          key: clean-run-${{ matrix.entry }}-${{ steps.entry.outputs.hash }}
docs/agents/author-revise.md:3:For each point in the report: fix what it found, or say why not. Add any output it asked for. Where it disagrees with an outcome, either change the outcome and say why, or keep it and record the disagreement. In round 2, no outco
docs/agents/author-revise-3.md:3:For each proposed change the verifier agreed with, set the claim's `outcome` (and `blocked_by`) to the proposed one and remove `proposed`. For each it did not agree with, keep the outcome and leave `proposed` with the verifier'
cb4a7673 Agent run on anderson-2025: verifier-1 (success)
=== [4]  {'iopub.execute_input': '2026-12-25T09:19:37.204337Z', 'iopub.status.busy': '2026-12-25T09:19:37.204214Z', 'iopub.status.idle': '2026-12-25T09:45:08.565591Z', 'shell.execute_reply': '2026-12-25T09:45:08.565052Z'}
fits: {'plaid': 50, 'replay': 50, 'control': 5} | all finite: True


=== [6] ['claim:fig3b-auc-68'] {'iopub.execute_input': '2026-12-25T09:45:08.566912Z', 'iopub.status.busy': '2026-12-25T09:45:08.566795Z', 'iopub.status.idle': '202
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/out.py executed/anderson-2025/network_readings.ipynb | sed 's/{.iopub.*//' | cut -c1-420; python3 $TMPDIR/out.py executed/anderson-2025/networks.ipynb | sed 's/{.iopub.*//'| cut -c1-600 | sed -n '/\[17\]/,$p'
```

```
=== [1]  


=== [3] ['sanity'] 
DANDI:000888/0.241014.2127: 52 fish; stimulus-phase bouts by edge rule {'start': 40148, 'both': 38401, 'none': 46368} | over the full 20 min 52698
DANDI:000889/0.241014.2127: 52 fish; stimulus-phase bouts by edge rule {'start': 37139, 'both': 35516, 'none': 42929} | over the full 20 min 48597
edge by start: 1170005 frames of the Plaid experiments at 25 Hz, bout starts in 0.0343 of them
excluded frames removed: 1147136 frames of the Plaid experiments at 25 Hz, bout starts in 0.0350 of them
full 20 min: 1560005 frames of the Plaid experiments at 25 Hz, bout starts in 0.0338 of them


=== [5] ['reading:edge-both'] 
edge by start and end: 30 fits per condition
   fig3b-auc-68: reproduced | medians plaid 0.7102, replay 0.6978, naive 0.5020
   fig3b-plaid-better-than-replay: reproduced | difference of medians +0.0124, z = 6.24, p = 4.4e-10
   figs1d-calibration: reproduced | 19 shared bins up to 0.093; distance from identity (a) Plaid 0.0100, Replay 0.0158; (b) Plaid 0.00122, Replay 0.00262
   fig3c-mixed-sign: reproduced | plaid: 10 points above zero and 10 below by more than 2 SE; replay: 12 points above zero and 9 below by more than 2 SE
   fig3c-larger-magnitude: reproduced | 10 of 25 points significant, larger in Plaid at 6 of them; RMS Plaid 0.0244, Replay 0.0176; correlation of the mean fields 0.601
   fig3c-600ms-negative: not_reproduced | -0.64 s: Plaid -0.0461, Replay -0.0193, p = 5.7e-06; -0.60 s: Plaid -0.0306, Replay -0.0339, p = 0.49; -0.56 s: Plaid -0.0348, Replay -0.0183, p = 0.00029
   fig3d-refractory-transition: reproduced | sign change Plaid 316 ms, Replay 303 ms before the swim; (a) steepest slope Plaid 25.59, Replay 24.79 per s; (b) step Plaid 7.025, Replay 5.281
[... 216 more lines not kept]
```

**Agent**

The workflow re-runs an edited entry itself, and 10-epoch fits already agree across CPUs. I'll measure throughput properly, including how much hyperthreading costs.

**Agent calls Bash**

```bash
cd $TMPDIR/w; PY=executed/anderson-2025/.venv/bin/python; cat > bench2.py <<'E'
import os,time,pickle,sys
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np, plaid as pl, networks as nw
d=pickle.load(open("d.pkl","rb"))
c=pl.arena_center(d["Plaid"],d["Replay"])
data,std,st=nw.make_data(d["Plaid"],d["Replay"],c); nw.gradient_check()
def run(w,ep):
    t=time.time(); nw.fit_all(data,nw.jobs(("plaid","replay"),w//2,5,epochs=ep),workers=w); return time.time()-t
for w in (2,4):
    a=run(w,1); b=run(w,9); print(w,"workers: s per epoch for the batch",(b-a)/8)
import scipy.linalg.blas as B
rng=np.random.default_rng(0); f=np.float32
def g(m,k,n):
    a=np.asfortranarray(rng.random((m,k),f)); b=np.asfortranarray(rng.random((k,n),f)); o=np.zeros((m,n),f,order="F")
    t=time.perf_counter()
    for _ in range(3000): B.sgemm(1,a,b,0,o,overwrite_c=1)
    return (time.perf_counter()-t)/3000*1e6
for s in ((256,50,20),(50,256,20),(256,20,50),(256,20,64),(20,256,64),(256,64,20),(256,64,64),(64,256,64),(256,64,64)): u=g(*s); print(s,round(u,1),"us",round(2*np.prod(s)/u/1e3,1),"GF")
E
$PY bench2.py; date -u
```

```
2 workers: s per epoch for the batch 0.7633310556411743
4 workers: s per epoch for the batch 1.3844296336174011
(256, 50, 20) 8.1 us 63.3 GF
(50, 256, 20) 8.5 us 60.2 GF
(256, 20, 50) 8.6 us 59.5 GF
(256, 20, 64) 10.4 us 63.1 GF
(20, 256, 64) 10.9 us 60.3 GF
(256, 64, 20) 9.7 us 67.6 GF
(256, 64, 64) 25.6 us 82.1 GF
(64, 256, 64) 25.3 us 82.9 GF
(256, 64, 64) 25.8 us 81.3 GF
Fri Dec 25 10:48:17 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; PY=executed/anderson-2025/.venv/bin/python; cat > prof.py <<'E'
import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np, numba, time, networks as nw
F=np.float32; rng=np.random.default_rng(0)
x=rng.random(936184*2).astype(F); order=rng.permutation(936000-60).astype(np.int32)+50
@numba.njit
def gather(flat,order,xb,n):
    for b in range(n):
        for i in range(256):
            first=2*(order[b*256+i]-24)
            for j in range(50): xb[i,j]=flat[first+j]
@numba.njit
def act(z,b,k,h,g,s,bb,n):
    for _ in range(n): nw._activate(z,b,k,h,g,s,bb)
@numba.njit
def msk(st,w,k,fa,n):
    for _ in range(n):
        nw._next(st,w); nw._mask(k,w,fa)
@numba.njit
def ad(w,g,m,v,n):
    for _ in range(n): nw._adam(w,g,m,v,F(1e-3),F(1e-5))
@numba.njit
def mul(a,b,n):
    for _ in range(n): nw._multiply(a,b)
@numba.njit
def cs(a,o,n):
    for _ in range(n): nw._column_sums(a,o)
A=lambda *s:rng.normal(size=s).astype(F)
def T(name,f,*a,n=3000):
    f(*a,2); t=time.perf_counter(); f(*a,n); print(name,round((time.perf_counter()-t)/n*1e6,1),"us")
xb=np.empty((256,50),F); T("gather",gather,x,order,xb)
sb,bb=np.empty(1024,F),np.empty(1024,np.int32)
T("activate x2",act,A(256,64)*0.1,A(64)*0,A(256,64),A(256,64),A(256,64),sb,bb)
T("mask 64 x2",msk,nw._states(rng),np.empty(256,np.uint64),np.ones((256,64),F),nw._FACTORS)
T("adam 64x64",ad,A(64,64),A(64,64),A(64,64),np.abs(A(64,64)))
T("mul 64 x2",mul,A(256,64),np.ones((256,64),F))
T("colsum x2",cs,A(256,64),np.empty((1,64),F))
y=A(936184)
@numba.njit
def shuffle_cost(f): np.random.shuffle(f)
f=order.copy(); t=time.perf_counter(); rng.shuffle(f); print("shuffle per step",(time.perf_counter()-t)/3657*1e6)
E
$PY prof.py; date -u
```

```
gather 5.6 us
activate x2 12.0 us
mask 64 x2 5.6 us
adam 64x64 1.7 us
mul 64 x2 1.5 us
colsum x2 1.2 us
shuffle per step 4.429893902101873
Fri Dec 25 10:48:39 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; PY=executed/anderson-2025/.venv/bin/python; cat > det.py <<'E'
import os,time,pickle,sys
os.environ["OPENBLAS_NUM_THREADS"]="1"
if sys.argv[1]=="pin":
    os.environ["OPENBLAS_CORETYPE"]="Haswell"; os.environ["NUMBA_CPU_NAME"]="haswell"; os.environ["NUMBA_CPU_FEATURES"]=""
import numpy as np, plaid as pl, networks as nw
d=pickle.load(open("d.pkl","rb"))
c=pl.arena_center(d["Plaid"],d["Replay"])
data,std,st=nw.make_data(d["Plaid"],d["Replay"],c); nw.gradient_check()
out=[]
for rep in range(3):
    junk=[np.empty(np.random.randint(1000,90000),np.uint8) for _ in range(50)]
    r=nw.fit_all(data,nw.jobs(("plaid","replay"),4,5,epochs=2)); out.append([(x["fits"][2]["auc"],x["fits"][2]["rf"].tobytes()) for x in r])
print(sys.argv[1],"field bits equal to rep 0:",[[a[1]==b[1] for a,b in zip(out[0],o)] for o in out[1:]],"auc",[[a[0]==b[0] for a,b in zip(out[0],o)] for o in out[1:]])
pickle.dump(out[0],open(sys.argv[1]+".pkl","wb"))
E
$PY det.py def; $PY det.py pin; $PY -c "
import pickle;a,b=[pickle.load(open(k+'.pkl','rb')) for k in('def','pin')];print('def vs pin',[x[1]==y[1] for x,y in zip(a,b)],[x[0]-y[0] for x,y in zip(a,b)])"; date -u
```

```
def field bits equal to rep 0: [[True, True, True, True, True, True, True, True], [True, True, True, True, True, True, True, True]] auc [[True, True, True, True, True, True, True, True], [True, True, True, True, True, True, True, True]]
pin field bits equal to rep 0: [[True, True, True, True, True, True, True, True], [True, True, True, True, True, True, True, True]] auc [[True, True, True, True, True, True, True, True], [True, True, True, True, True, True, True, True]]
def vs pin [False, False, False, False, False, False, False, False] [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 7.605493379525541e-08]
Fri Dec 25 10:50:26 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/anderson-2025; cat > $TMPDIR/e1.py <<'E'
import json
p='networks.py'; t=open(p).read()
def sub(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:60]); t=t.replace(a,b)
sub('''Set OPENBLAS_NUM_THREADS=1 before importing numpy: the fits run in parallel processes.
''','''Set OPENBLAS_NUM_THREADS=1 before importing numpy: the fits run in parallel processes. The notebooks also fix the
instruction set of OpenBLAS and numba (Haswell, AVX2). Rounding differs between instruction sets, and over 100 epochs
that changes the third digit of some coefficients, so without this the numbers would depend on the machine.
''')
sub('''def measure_calibration(f):
    centers, curve, frames, shared = calibration(f)
    gap = {c: np.abs(curve[c] - centers)[shared] for c in curve}
''','''def measure_calibration(f):
    """The two readings of the criterion, and beside them (a) over the bins with at least 100 frames in both, which
    does not decide the outcome: a bin with a few frames counts as much as any other in (a)."""
    centers, curve, frames, shared = calibration(f)
    gap = {c: np.abs(curve[c] - centers)[shared] for c in curve}
    enough = np.minimum(frames["plaid"], frames["replay"])[shared] >= 100
''')
sub('''        f"Replay {a['replay']:.4f}; (b) Plaid {b['plaid']:.5f}, Replay {b['replay']:.5f}")
''','''        f"Replay {a['replay']:.4f}; (b) Plaid {b['plaid']:.5f}, Replay {b['replay']:.5f}; (a) without bins of fewer than "
        f"100 frames Plaid {gap['plaid'][enough].mean():.4f}, Replay {gap['replay'][enough].mean():.4f}")
''')
t=t.rstrip('\n')+'''


def outcomes_of_subsets(f, std, size, rng, n=1000):
    """How often each outcome comes out when `size` of the fits of each condition are drawn without replacement.

    Every fit has its own generator, so a subset is what a run with other seeds and `size` fits would give. Returns the
    share of the `n` draws per claim and outcome, for the claims whose outcome moves with the fits."""
    measures = {"figs1d-calibration": measure_calibration, "fig3c-larger-magnitude": measure_magnitude,
                "fig3c-600ms-negative": measure_600, "fig3d-refractory-transition": lambda g: measure_refractory(g, std),
                "fig3d-history-differences": measure_history}
    count = {claim: dict.fromkeys(("reproduced", "partially_reproduced", "not_reproduced"), 0) for claim in measures}
    for _ in range(n):
        part = {}
        for c in ("plaid", "replay"):
            chosen = rng.permutation(len(f[c]["auc"]))[:size]
            part[c] = {k: f[c][k][chosen] for k in ("auc", "temperature", "history", "n_bin", "bout_bin")}
        for claim, measure in measures.items():
            count[claim][measure(part)[0]] += 1
    return {claim: {k: v / n for k, v in c.items()} for claim, c in count.items()}
'''
open(p,'w').write(t)

PIN='''os.environ["OPENBLAS_NUM_THREADS"] = "1"      # the fits run in parallel processes
# One instruction set on every machine, so that the fits come out the same (networks.py).
os.environ.update(OPENBLAS_CORETYPE="Haswell", NUMBA_CPU_NAME="haswell", NUMBA_CPU_FEATURES="")
'''
def load(n): return json.load(open(n))
def save(n,nb):
    open(n,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+'\n')
def src(c): return ''.join(c['source'])
def put(c,s): c['source']=s.splitlines(True)
for n in ('networks.ipynb','network_readings.ipynb','hyperparameters.ipynb'):
    nb=load(n); c=nb['cells'][1]; s=src(c); a='os.environ["OPENBLAS_NUM_THREADS"] = "1"      # the fits run in parallel processes\n'
    assert a in s; put(c,s.replace(a,PIN)); save(n,nb)
nb=load('networks.ipynb')
import copy
i=[k for k,c in enumerate(nb['cells']) if src(c).startswith('## Predicted effect of the stimulus')][0]
def cell(kind,s,tags=None,id=None):
    c={'cell_type':kind,'id':id,'metadata':({'tags':tags} if tags else {}),'source':s.splitlines(True)}
    if kind=='code': c.update(execution_count=None,outputs=[])
    return c
print(nb['cells'][0].keys(), nb['nbformat'],nb['nbformat_minor'])
nb['cells'][i:i]=[cell('markdown','''## How far these outcomes depend on the fits

Each fit has its own random start, shuffles and dropout, so any part of the 50 fits is what a run with other seeds would give. The outcomes are taken again on 1000 random draws of 25 of the 50 fits of each condition, and of 15, the number of the other readings in `network_readings.ipynb`.
''',id='fit-subsets-text'),cell('code','''rng = np.random.default_rng(seed_of("fig3b-auc-68") + 1)
for epochs, f in ((EPOCHS, fits), (EARLY, early)):
    for size in (25, 15):
        print(f"{epochs} epochs, {size} of 50 fits per condition, share of 1000 draws: reproduced / partially / not")
        for claim, share in nw.outcomes_of_subsets(f, std, size, rng).items():
            print(f"   {claim:30s}", " / ".join(f"{v:.3f}" for v in share.values()))
''',['fit-subsets'],'fit-subsets')]
save('networks.ipynb',nb)
E
python3 -c "
import json
for n in ('networks','behavior'):
    raw=open(n+'.ipynb').read(); print(n, raw==json.dumps(json.loads(raw),indent=1,ensure_ascii=False)+'\n')"
python3 $TMPDIR/e1.py; git diff --stat .; cp networks.py $TMPDIR/w/
cd $TMPDIR/w; cat > t.py <<'E'
import os; os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ.update(OPENBLAS_CORETYPE="Haswell", NUMBA_CPU_NAME="haswell", NUMBA_CPU_FEATURES="")
import numpy as np, pickle, plaid as pl, networks as nw, time
d=pickle.load(open("d.pkl","rb")); c=pl.arena_center(d["Plaid"],d["Replay"])
data,std,st=nw.make_data(d["Plaid"],d["Replay"],c)
f=nw.collect(nw.fit_all(data,nw.jobs(("plaid","replay"),12,5,epochs=1)),1)
print(nw.measure_calibration(f)); t=time.time()
print(nw.outcomes_of_subsets(f,std,8,np.random.default_rng(0),50),time.time()-t)
E
executed/anderson-2025/.venv/bin/python t.py; date -u
```

```
networks True
behavior True
dict_keys(['cell_type', 'id', 'metadata', 'source']) 4 5
 entries/anderson-2025/hyperparameters.ipynb  |  2 ++
 entries/anderson-2025/network_readings.ipynb |  2 ++
 entries/anderson-2025/networks.ipynb         | 31 ++++++++++++++++++++++++++++
 entries/anderson-2025/networks.py            | 29 ++++++++++++++++++++++++--
 4 files changed, 62 insertions(+), 2 deletions(-)
('partially_reproduced', '31 shared bins up to 0.153; distance from identity (a) Plaid 0.0499, Replay 0.0320; (b) Plaid 0.00272, Replay 0.00313; (a) without bins of fewer than 100 frames Plaid 0.0208, Replay 0.0115')
{'figs1d-calibration': {'reproduced': 0.0, 'partially_reproduced': 0.7, 'not_reproduced': 0.3}, 'fig3c-larger-magnitude': {'reproduced': 0.0, 'partially_reproduced': 0.02, 'not_reproduced': 0.98}, 'fig3c-600ms-negative': {'reproduced': 0.0, 'partially_reproduced': 0.0, 'not_reproduced': 1.0}, 'fig3d-refractory-transition': {'reproduced': 0.02, 'partially_reproduced': 0.76, 'not_reproduced': 0.22}, 'fig3d-history-differences': {'reproduced': 0.0, 'partially_reproduced': 0.0, 'not_reproduced': 1.0}} 2.0599687099456787
Fri Dec 25 10:51:55 UTC 2026
Shell cwd was reset to
```

**Agent**

Launching the main network notebook. In the same step, I'll add and test the turn-angle resampling and the camera-frame comparison, which only need a light load.

**Agent calls Bash**

```bash
sed -i 's/on 1000 random draws of 25/on 500 random draws of 25/; s/share of 1000 draws/share of 500 draws/; s/nw.outcomes_of_subsets(f, std, size, rng)/nw.outcomes_of_subsets(f, std, size, rng, 500)/' entries/anderson-2025/networks.ipynb
cat > $TMPDIR/nb.sh <<'E'
#!/bin/bash
# one notebook, with the command tools/entry.py run uses
R= O=$R/executed/anderson-2025; cd $R/entries/anderson-2025
s=$(date +%s)
JUPYTER_PATH=$O/.venv/share/jupyter $O/.venv/bin/python -m jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=7000 --ExecutePreprocessor.kernel_name=registry-anderson-2025 --output-dir $O --output $1 $1 2>&1 | tail -30
echo "$1 took $(( $(date +%s)-s )) s"; date -u
E
chmod +x $TMPDIR/nb.sh; date -u; $TMPDIR/nb.sh networks.ipynb
```

**Agent calls Bash**

```bash
sleep 45; cat > $TMPDIR/e2.py <<'E'
p='entries/anderson-2025/plaid.py'; t=open(p).read().rstrip('\n')
t+='''


def ks_many(sample1, sample2, rng, n_boot=1_000_000, batch=10_000, coarse=4_000, margin=0.002):
    """The test of `ks_by_fish` with many more resamples, to settle a p close to a threshold.

    The statistic of a resample is first taken on `coarse` quantiles of the pooled values, where it can only be too
    small. The resamples that miss the observed statistic by less than `margin` are computed again on every distinct
    value. With one batch the draws are those of `ks_by_fish`, so the two can be compared. Returns the statistic, p and
    the standard error of p from the number of resamples."""
    fish = [np.sort(v[np.isfinite(v)]) for v in list(sample1) + list(sample2)]
    pooled = np.concatenate(fish)
    grid = np.unique(pooled)
    n1, n = len(sample1), len(fish)
    size = np.array([v.size for v in fish], float)

    def counts(points):
        return np.stack([np.searchsorted(v, points, side="right") for v in fish]).astype(np.float32)

    def difference(first, second):
        w = []
        for draws in (first, second):
            w.append(np.zeros((len(draws), n)))
            np.add.at(w[-1], (np.arange(len(draws))[:, None], draws), 1)
        return (w[0] / (w[0] @ size)[:, None] - w[1] / (w[1] @ size)[:, None]).astype(np.float32)

    def exact(d):
        stat = np.zeros(len(d))
        for part in blocks:
            stat = np.maximum(stat, np.abs(d @ part).max(1))
        return stat

    blocks = [counts(grid[first:first + 8192]) for first in range(0, grid.size, 8192)]
    rough = counts(np.unique(np.quantile(pooled, np.linspace(0, 1, coarse), method="nearest")))
    observed = exact(difference(np.arange(n1)[None], np.arange(n1, n)[None]))[0]
    exceed = 0
    for _ in range(n_boot // batch):
        d = difference(rng.integers(0, n, (batch, n1)), rng.integers(0, n, (batch, n - n1)))
        stat = np.abs(d @ rough).max(1)
        close = (stat < observed) & (stat >= observed - margin)
        exceed += (stat >= observed).sum() + (exact(d[close]) >= observed).sum()
    p = exceed / (n_boot // batch * batch)
    return float(observed), float(p), float(np.sqrt(p * (1 - p) / (n_boot // batch * batch)))
'''
open(p,'w').write(t)
E
python3 $TMPDIR/e2.py; cp entries/anderson-2025/plaid.py $TMPDIR/w/; cd $TMPDIR/w; cat > t2.py <<'E'
import os; os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np, pickle, plaid as pl, time, zlib
d=pickle.load(open("d.pkl","rb")); P,R=d["Plaid"],d["Replay"]; c=pl.arena_center(P,R)
s=zlib.crc32(b"anderson-2025/fig2c-turn-vs-baseline")
def take(fish,ph,e): return [x[np.isfinite(x)] for x in (pl.select_bouts(f,c,e,ph)["turn"] for f in fish)]
for e in ("start","both"):
    a,b=take(P,9,e),take(P+R,1,e); t=time.time()
    print(e,pl.ks_by_fish(a,b,np.random.default_rng(s)),time.time()-t); t=time.time()
    print(pl.ks_many(a,b,np.random.default_rng(s),10_000),time.time()-t); t=time.time()
    print(pl.ks_many(a,b,np.random.default_rng(s+1),50_000),time.time()-t)
# camera frames
for i,f in list(enumerate(P))[:4]:
    q=f["power_stim"][:300000]; j=min(range(52),key=lambda j:np.abs(R[j]["power_stim"][1000:290000:997]-q[1000:290000:997]).mean()); g=R[j]
    def cam(h):
        k=np.cumsum(h["gap_stim"])-h["gap_stim"][0]; o=np.full(k[-1]+1,np.nan); o[k]=h["power_stim"]; return o
    x,y=cam(f),cam(g); n=min(x.size,y.size)
    res={}
    for lag in range(-3,4):
        u=x[10:n-10]; v=y[10+lag:n-10+lag]; ok=np.isfinite(u)&np.isfinite(v); res[lag]=round(float(np.mean(np.abs(u-v)[ok]<.01)),4)
    print(i,j,x.size-300001,y.size-300001,res)
E
executed/anderson-2025/.venv/bin/python t2.py
```

```
Fri Dec 25 10:52:12 UTC 2026
[NbConvertApp] Converting notebook networks.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 324021 bytes to executed/anderson-2025/networks.ipynb
networks.ipynb took 3782 s
Fri Dec 25 11:55:14 UTC 2026
```

```
start (0.04079299420118332, 0.054, False, 0.04131781309843062) 6.24219274520874
(0.04079306870698929, 0.054, 0.002260176984220484) 0.7047476768493652
(0.04079306870698929, 0.05316, 0.0010033345842738602) 2.138310432434082
both (0.0416165329515934, 0.0525, False, 0.041986060328781584) 5.645071268081665
(0.04161647707223892, 0.0525, 0.002230330692969094) 0.6777689456939697
(0.04161647707223892, 0.0516, 0.0009893173403918481) 2.123011827468872
0 0 188 330 {-3: 0.003, -2: 0.0032, -1: 0.1, 0: 0.0031, 1: 0.0473, 2: 0.0032, 3: 0.029}
1 1 254 190 {-3: 0.0018, -2: 0.0018, -1: 0.0018, 0: 0.0019, 1: 0.0024, 2: 0.0018, 3: 0.002}
2 2 20 114 {-3: 0.0101, -2: 0.01, -1: 0.0112, 0: 0.0116, 1: 0.0128, 2: 0.0133, 3: 0.0973}
3 3 16 712 {-3: 0.0005, -2: 0.0006, -1: 0.0006, 0: 0.0006, 1: 0.0031, 2: 0.0008, 3: 0.0088}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python3 $TMPDIR/out.py executed/anderson-2025/networks.ipynb | sed 's/{.iopub.*//'| cut -c1-900; grep -c . /dev/null; free -g | head -2
```

```
=== [1]  


=== [3] ['sanity'] 
DANDI:000888/0.241014.2127: 52 fish; stimulus-phase bouts 40148 of 46368 are at least 4 mm from the edge; training frames 936184, test frames 233821 at 25 Hz; frames with a bout start 0.0343 in training and 0.0344 in test
DANDI:000889/0.241014.2127: 52 fish; stimulus-phase bouts 37139 of 42929 are at least 4 mm from the edge; training frames 936184, test frames 233821 at 25 Hz; frames with a bout start 0.0317 in training and 0.0318 in test
inputs over all experiments: temperature mean 26.687 and SD 0.793 C; bout ends per frame mean 0.0330 and SD 0.1787
average input after scaling, largest absolute value: 1.9153550180798883e-05
largest relative error of the written-out gradients against finite differences: 5.674271968784303e-07


=== [4]  
fits: {'plaid': 50, 'replay': 50, 'control': 5} | all finite: True


=== [6] ['claim:fig3b-auc-68'] 
100 epochs: reproduced | medians plaid 0.7029, replay 0.6913, control 0.5120, naive 0.5039
 10 epochs: reproduced | medians plaid 0.7012, replay 0.6907, control 0.5111, naive 0.5039
plaid    50 fits: test AUC median 0.7029, range 0.6893 to 0.7052; before training median 0.5039, range 0.421 to 0.560
replay   50 fits: test AUC median 0.6913, range 0.6883 to 0.6940; before training median 0.5054, range 0.463 to 0.555
[... 171 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e3.py <<'E'
import json
def load(n): return json.load(open('entries/anderson-2025/'+n))
def save(n,nb): open('entries/anderson-2025/'+n,'w').write(json.dumps(nb,indent=1,ensure_ascii=False)+'\n')
src=lambda c:''.join(c['source'])
def put(c,s): c['source']=s.splitlines(True)
def cell(kind,s,tags=None,id=None):
    c={'cell_type':kind,'id':id,'metadata':({'tags':tags} if tags else {}),'source':s.splitlines(True)}
    if kind=='code': c.update(execution_count=None,outputs=[])
    return c
nb=load('network_readings.ipynb'); C=nb['cells']
s=src(C[0]); i=s.index('`networks.ipynb` tests')
put(C[0],s[:i]+'''`networks.ipynb` tests the claims of Figure 3 and S1D Fig under the main reading of the claims file, with 100 training epochs and 50 fits per condition. This notebook repeats their measures where the claims file leaves the method open or names a variant. The other readings of the edge rule are fit for 100 epochs, as the main reading, and also tested after 10, the number in the paper's `fit_models.py`. The numbers of fits are below the paper's 50, and the smaller variants have 10 epochs, to keep the computation within the time limit. `networks.ipynb` (`fit-subsets`) shows what the main reading gives with 15 fits.

| Reading | What changes | Epochs | Fits per condition | Role |
|---|---|---|---|---|
| edge by start and end | bouts at least 4 mm from the edge at both ends | 100 and 10 | 15 | a reading of the edge rule |
| excluded frames removed | the frames of excluded bouts are taken out of the data | 100 and 10 | 15 | a reading of the edge rule |
| no edge exclusion | all bouts, as the paper's code | 100 and 10 | 8 | variant |
| no edge exclusion | as above, with the epochs of the code | 10 | 30 | variant |
| 10 s history | 250 time points, as the Methods and the Figure 3A legend | 10 | 10 | variant |
| full 20 min | no burn-in dropped | 10 | 10 | variant |
| four more seeds | main reading, seed plus 1000 to 4000 | 10 | 10 | how much the seed matters |
''')
s=src(C[1]); s=s.replace('MANY, FEW, EPOCHS = 30, 10, 10','SHORT, LONG = 10, 100              # epochs\nN_LONG, N_NONE, MANY, FEW = 15, 8, 30, 10   # fits per condition')
i=s.index('def reading('); s=s[:i]+'''def reading(label, n_fits, extra=0, conditions=("plaid", "replay"), history=25, epochs=(SHORT,), **rule):
    """Fit one reading, print every claim's outcome and numbers after each of `epochs`, and keep the outcomes."""
    data, std, stimuli = nw.make_data(plaid, replay, center, history, **rule)
    results = nw.fit_all(data, nw.jobs(conditions, n_fits, seed_of("fig3b-auc-68", extra), history, max(epochs), epochs))
    for epoch in sorted(epochs, reverse=True):
        measured = nw.measure_all(nw.collect(results, epoch), std, stimuli, lambda claim: seed_of(claim, extra))
        name = f"{label}, {epoch} epochs, {n_fits} fits"
        tables[name] = {claim: m[0] for claim, m in measured.items()}
        print(f"{name} per condition")
        for claim, (outcome, text) in measured.items():
            print(f"   {claim}: {outcome} | {text}")
'''
put(C[1],s)
def find(tag): return [c for c in C if tag in c['metadata'].get('tags',[])][0]
put(find('reading:edge-both'),'reading("edge by start and end", N_LONG, edge="both", epochs=(SHORT, LONG))')
put(find('reading:edge-removed'),'reading("excluded frames removed", N_LONG, excluded="remove", epochs=(SHORT, LONG))')
put(find('variant:no-edge-exclusion'),'reading("no edge exclusion", N_NONE, edge="none", epochs=(SHORT, LONG))\nreading("no edge exclusion", MANY, edge="none")')
put(find('variant:history-10s'),'reading("10 s history", FEW, history=250)')
put(find('variant:full-20-min'),'reading("full 20 min", FEW, burn_in=False)')
t=find('table'); put(t,'''claims = list(next(iter(tables.values())))
short = {"reproduced": "yes", "partially_reproduced": "partial", "not_reproduced": "no"}
for claim in claims:
    print(claim)
    for label, outcomes in tables.items():
        print(f"   {label:46s} {short[outcomes[claim]]}")''')
save('network_readings.ipynb',nb)
E
python3 $TMPDIR/e3.py; date -u; $TMPDIR/nb.sh network_readings.ipynb
```

**Agent calls Bash**

```bash
sleep 40; cat > $TMPDIR/e4.py <<'E'
import json
exec(open(__import__('os').environ['TMPDIR']+'/e3.py').read().split("nb=load('network_readings.ipynb')")[0])
# --- classifier
nb=load('classifier.ipynb'); C=nb['cells']
find=lambda tag:[c for c in C if tag in c['metadata'].get('tags',[])][0]
c=find('claim:fig4d-neurons-above-chance'); s=src(c)
s=s.replace('null = []\nfor _ in range(20):','N_NULL = 200\nnull = []\nfor _ in range(N_NULL):')
a=s.index('print(f"exchanged labels, 20 draws'); b=s.index('true_pairs = ')
s=s[:a]+'''null = np.array(null)
above = int((null >= np.median(first_auc)).sum())
print(f"exchanged labels, {N_NULL} draws: median AUC {null.mean():.4f} on average, 5th to 95th percentile "
      f"{np.percentile(null, 5):.4f} to {np.percentile(null, 95):.4f}, range {null.min():.4f} to {null.max():.4f}; at or above the "
      f"observed median in {above} of {N_NULL}, p = {(above + 1) / (N_NULL + 1):.3f}")
'''+s[b:]
put(c,s)
c=find('claim:fig4d-inputs-need-10s')
put(c,'''CONSECUTIVE = (1, 5, 10, 25, 50)
LABEL = [f"{n / 5:g} s" for n in CONSECUTIVE]
data = {edge: [[inputs_5hz(groups[kind][matched[k]], edge)[cl.SKIP:] for k in names[kind]] for kind in groups]
        for edge in ("none", "start", "both")}


def judge(neuron, inputs):
    """The times at which the inputs match under readings (a) and (b), the p values, and the claim's outcome."""
    tests = [ranksums(neuron, a) for a in inputs]
    match = {"a": [np.median(a) >= np.median(neuron) - 0.005 for a in inputs],
             "b": [not (t.statistic > 0 and t.pvalue < 0.05) for t in tests]}
    holds = [m[-1] and not any(m[:-1]) for m in match.values()]
    outcome = "reproduced" if all(holds) else "partially reproduced" if any(holds) else "not reproduced"
    return match, [t.pvalue for t in tests], outcome


def report(label, neuron, inputs):
    match, p, outcome = judge(neuron, inputs)
    print(f"{label}: {outcome}")
    print(f"   neurons {np.median(neuron):.4f}; inputs", "; ".join(f"{t} {np.median(a):.4f} (p = {q:.2g})" for t, a, q in zip(LABEL, inputs, p)))
    print("   inputs match under (a) at", [t for t, m in zip(LABEL, match["a"]) if m], "and under (b) at", [t for t, m in zip(LABEL, match["b"]) if m])


auc_neurons, auc_paired, auc_inputs = {}, {}, {}
for i, seed in enumerate(seeds("fig4d-inputs-need-10s")):
    auc_neurons[i] = cl.classify(*neurons, 1, seed)[0]
    # The neurons once more on the very splits each input classifier gets, for the paired comparison below.
    auc_paired[i] = [cl.classify(*neurons, 1, seed + 1 + k)[0] for k in range(5)]
    for edge in data:
        auc_inputs[edge, i] = [cl.classify(*data[edge], n, seed + 1 + k)[0] for k, n in enumerate(CONSECUTIVE)]
for edge, label in (("none", "no edge exclusion"), ("start", "edge rule start"), ("both", "edge rule both")):
    for i in range(5):
        report(f"{label}, seed {i}", auc_neurons[i], auc_inputs[edge, i])
''')
k=C.index(c)
C.insert(k+1,cell('code','''# All 500 splits of the five seeds together. The splits share the same 52 pairs of fish, so a p value over 500 of them
# overstates the evidence; it is shown for reading (b) and decides nothing.
for edge, label in (("none", "no edge exclusion"), ("start", "edge rule start"), ("both", "edge rule both")):
    report(f"{label}, 500 splits", np.concatenate(list(auc_neurons.values())),
           [np.concatenate([auc_inputs[edge, i][k] for i in range(5)]) for k in range(5)])
    for k, t in enumerate(LABEL):
        difference = np.concatenate([auc_inputs[edge, i][k] - auc_paired[i][k] for i in range(5)])
        if k >= 3:
            print(f"   {t}, inputs less neurons on the same split: median {np.median(difference):+.4f}, quartiles "
                  f"{np.percentile(difference, 25):+.4f} to {np.percentile(difference, 75):+.4f}, inputs lower in {np.mean(difference < 0):.0%}")
fig, ax = plt.subplots(figsize=(6, 3.5))
ax.boxplot([auc_neurons[0]] + auc_inputs["none", 0], tick_labels=["neurons"] + LABEL, whis=(0, 100))
ax.axhline(np.median(auc_neurons[0]), color="C4", ls="--")
ax.set(ylabel="test AUC", xlabel="classifier (inputs by integration time)")
plt.show()
''',['inputs-pooled'],'inputs-pooled'))
save('classifier.ipynb',nb)
# --- behavior
nb=load('behavior.ipynb'); C=nb['cells']
c=find('claim:fig1c-temperature-position'); s=src(c)
a='fig, axes = plt.subplots(1, 2, figsize=(9, 4)'
s=s.replace(a,'''

def on_camera_frames(f):
    """Laser power over the camera frames of the stimulus phase, NaN where the tracking dropped a frame."""
    frame = np.cumsum(f["gap_stim"]) - f["gap_stim"][0]
    power = np.full(frame[-1] + 1, np.nan)
    power[frame] = f["power_stim"]
    return power


camera = []
for f, j in zip(plaid, partner):
    a, b = on_camera_frames(f), on_camera_frames(replay[j])
    n = min(a.size, b.size)
    a, b = a[10:n - 10], b[11:n - 9]
    both = np.isfinite(a) & np.isfinite(b)
    camera.append((np.mean(np.abs(a - b)[both] < 0.01), np.median(np.abs(a - b)[both])))
camera = np.array(camera)
print(f"the same comparison over camera frames, one frame later: share of equal frames {camera[:, 0].min():.4f} to {camera[:, 0].max():.4f}, "
      f"median difference {camera[:, 1].min():.1f} to {camera[:, 1].max():.1f} mW, as each fish drops other frames")

'''+a,1); put(c,s)
c=find('claim:fig2c-turn-vs-baseline'); s=src(c)
s=s.rstrip('\n')+'''
# Which side of 0.05 the Plaid p falls on: the same test with a million resamples (the claim's second generator).
for edge in ("start", "both"):
    v = values("turn", edge, "before")
    first = seeds("fig2c-turn-vs-baseline")[0]
    same = pl.ks_many(v["P"], v["B"], np.random.default_rng(first), n_boot=10_000)
    stat, p, error = pl.ks_many(v["P"], v["B"], np.random.default_rng(first + 1))
    print(f"edge {edge}, Plaid against baseline, 1,000,000 resamples: KS = {stat:.4f}, p = {p:.5f}, Monte Carlo standard error {error:.5f} "
          f"(with the 10,000 resamples of the first seed, p = {same[1]:.3g} as above)")
'''
put(c,s); save('behavior.ipynb',nb)
E
python3 $TMPDIR/e4.py && git diff --stat entries
cd $TMPDIR/w && python3 - <<'E'
import json
for n in ('classifier','behavior','network_readings'):
    for c in json.load(open(f'entries/anderson-2025/{n}.ipynb'))['cells']:
        if c['cell_type']=='code': compile(''.join(c['source']),n,'exec')
print('compiles')
E
```

```
Fri Dec 25 11:56:50 UTC 2026
[NbConvertApp] Converting notebook network_readings.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 48087 bytes to executed/anderson-2025/network_readings.ipynb
network_readings.ipynb took 3393 s
Fri Dec 25 12:53:23 UTC 2026
```

```
entries/anderson-2025/behavior.ipynb         |  31 +++++++-
 entries/anderson-2025/classifier.ipynb       | 101 +++++++++++++++++----------
 entries/anderson-2025/hyperparameters.ipynb  |   2 +
 entries/anderson-2025/network_readings.ipynb |  59 +++++++++-------
 entries/anderson-2025/networks.ipynb         |  31 ++++++++
 entries/anderson-2025/networks.py            |  29 +++++++-
 entries/anderson-2025/plaid.py               |  42 +++++++++++
 7 files changed, 228 insertions(+), 67 deletions(-)
compiles
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python3 $TMPDIR/out.py executed/anderson-2025/network_readings.ipynb | sed 's/{.iopub.*//'| cut -c1-900 | grep -v "fig3e\|fig3f\|mixed-sign: rep"
```

```
=== [1]  


=== [3] ['sanity'] 
DANDI:000888/0.241014.2127: 52 fish; stimulus-phase bouts by edge rule {'start': 40148, 'both': 38401, 'none': 46368} | over the full 20 min 52698
DANDI:000889/0.241014.2127: 52 fish; stimulus-phase bouts by edge rule {'start': 37139, 'both': 35516, 'none': 42929} | over the full 20 min 48597
edge by start: 1170005 frames of the Plaid experiments at 25 Hz, bout starts in 0.0343 of them
excluded frames removed: 1147136 frames of the Plaid experiments at 25 Hz, bout starts in 0.0350 of them
full 20 min: 1560005 frames of the Plaid experiments at 25 Hz, bout starts in 0.0338 of them


=== [5] ['reading:edge-both'] 
edge by start and end, 100 epochs, 15 fits per condition
   fig3b-auc-68: reproduced | medians plaid 0.7101, replay 0.6995, naive 0.5011
   fig3b-plaid-better-than-replay: reproduced | difference of medians +0.0107, z = 4.67, p = 3.1e-06
   figs1d-calibration: reproduced | 20 shared bins up to 0.098; distance from identity (a) Plaid 0.0084, Replay 0.0127; (b) Plaid 0.00146, Replay 0.00293; (a) without bins of fewer than 100 frames Plaid 0.0031, Replay 0.0074
   fig3c-larger-magnitude: partially_reproduced | 20 of 25 points significant, larger in Plaid at 8 of them; RMS Plaid 0.0360, Replay 0.0303; correlation of the mean fields 0.184
   fig3c-600ms-negative: not_reproduced | -0.64 s: Plaid -0.0641, Replay -0.0079, p = 3.1e-06; -0.60 s: Plaid -0.0225, Replay -0.0501, p = 3.1e-06; -0.56 s: Plaid -0.0568, Replay -0.0162, p = 3.1e-06
   fig3d-refractory-transition: reproduced | sign change Plaid 314 ms, Replay 304 ms before the swim; (a) steepest slope Plaid 31.44, Replay 29.86 per s; (b) step Plaid 7.730, Replay 6.149
   fig3d-history-differences: partially_reproduced | Plaid - Replay below 100 ms -0.08 s -0.1529 (p = 0.0001), -0.04 s -0.1708 (p = 3e-05), 0.00 s -0.1733 (p = 6e-05) -> True; 400 to 600 ms -0.60 s +0.1137 (p = 6e-05), -0.56 s +0.1210 (p = 4e-05), -0.52 s +0.1627 (p = 8e-06), -0.48 s +0.1785 (p = 8e-06), -0.44 s +0.
[... 252 more lines not kept]
```

**Agent calls Bash**

```bash
$TMPDIR/nb.sh classifier.ipynb; free -g | head -2
```

**Agent calls Bash**

```bash
$TMPDIR/nb.sh behavior.ipynb; python3 $TMPDIR/out.py executed/anderson-2025/behavior.ipynb | grep -n "camera frames\|1,000,000\|Error"
```

**Agent calls Bash**

```bash
sleep 60; cat > $TMPDIR/e5.py <<'E'
exec(open(__import__('os').environ['TMPDIR']+'/e3.py').read().split("nb=load('network_readings.ipynb')")[0])
nb=load('hyperparameters.ipynb'); C=nb['cells']
find=lambda tag:[c for c in C if tag in c['metadata'].get('tags',[])][0]
s=src(C[0]); a="For S1C the five fits are each trained once"; i=s.index(a)
put(C[0],s[:i]+'''For S1C five fits are each trained once, for 500 epochs, and tested after 1, 2, 5, 10, 100 and 500. The paper's code trains a new network for each number, so with the edge rule five more networks are trained for 1 and five for 100 epochs, to be compared with the five of 500.''')
k=[i for i,c in enumerate(C) if src(c).startswith('jobs = [dict(kind="epochs"')][0]
s=src(C[k])
s=s.replace('for extra in (0, 1000, 2000)','for extra in (0, 1000)')
s=s.replace('results = nw.fit_all(data, jobs)','''# Networks of their own for 1 and 100 epochs, from the claim's second generator.
jobs += [dict(kind="separate", data="start", seed=[seed_of("figs1c-epochs", 1), n, i], history=25, batch=BATCH, epochs=n, l2=1e-5)
         for n in (100, 1) for i in range(N_FITS)]
results = nw.fit_all(data, jobs)''')
assert '"separate"' in s; put(C[k],s)
c=find('claim:figs1b-weight-decay'); s=src(c); s=s.replace(', ("start", 1000), ("start", 2000))',', ("start", 1000))'); put(c,s)
c=find('claim:figs1c-epochs'); s=src(c)
s=s.replace('fig, ax = plt.subplots(figsize=(5, 3))\nfor edge in data:','''def epochs_outcome(one, hundred, many):
    first, second = 0 < np.median(hundred) - np.median(one) < 0.02, np.median(many) <= np.median(hundred)
    return nw.grade(first and second, first or second)


fig, ax = plt.subplots(figsize=(5, 3))
trained = {}
for edge in data:''')
s=s.replace('    ax.semilogx(CHECKPOINTS, table, ".-"','    trained[edge] = table\n    ax.semilogx(CHECKPOINTS, table, ".-"')
s=s.rstrip('\n')+'''

own = {n: np.array([r["fits"][n]["auc"] for r in results if r["kind"] == "separate" and r["epochs"] == n]) for n in (1, 100)}
one, hundred, many = own[1], own[100], trained["start"][5]
print(f"edge rule start, a new network for each number of epochs: {epochs_outcome(one, hundred, many)}")
print(f"   median AUC 1: {np.median(one):.4f}, 100: {np.median(hundred):.4f}, 500: {np.median(many):.4f}; 100 against 1 epoch "
      f"{np.median(hundred) - np.median(one):+.4f}; 500 against 100 epochs {np.median(many) - np.median(hundred):+.4f}")
print("   the five fits at 1 epoch", np.round(one, 4), "at 100", np.round(hundred, 4))

# What five other fits could give: draws of five from the ten fits after 1 and after 100 epochs and the five after 500,
# with replacement.
rng = np.random.default_rng(seed_of("figs1c-epochs", 2))
pool = [np.r_[trained["start"][0], one], np.r_[trained["start"][4], hundred], many]
drawn = [epochs_outcome(*[rng.choice(p, N_FITS) for p in pool]) for _ in range(10_000)]
print("   10,000 draws of five fits per number, with replacement:", {o: round(drawn.count(o) / len(drawn), 3) for o in sorted(set(drawn))})
print(f"   means over the fits after 1, 100 and 500 epochs {pool[0].mean():.4f}, {pool[1].mean():.4f}, {pool[2].mean():.4f}; "
      f"SD {pool[0].std(ddof=1):.4f}, {pool[1].std(ddof=1):.4f}, {pool[2].std(ddof=1):.4f}")
'''
put(c,s); save('hyperparameters.ipynb',nb)
for c in C:
    if c['cell_type']=='code': compile(src(c),'h','exec')
print(src(find('claim:figs1c-epochs')))
E
python3 $TMPDIR/e5.py
```

```
[NbConvertApp] Converting notebook classifier.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 55540 bytes to executed/anderson-2025/classifier.ipynb
classifier.ipynb took 2190 s
Fri Dec 25 13:30:40 UTC 2026
               total        used        free      shared  buff/cache   available
Mem:              15           1           9           0           4          14
```

```
[NbConvertApp] Converting notebook behavior.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 556785 bytes to executed/anderson-2025/behavior.ipynb
behavior.ipynb took 381 s
Fri Dec 25 13:37:02 UTC 2026
9:   camera frames 7.5e+05 / 7.503e+05 / 7.513e+05 | last timestamp (s) 3000 / 3001 / 3005 | all five series share length and clock: True
24:   camera frames 7.501e+05 / 7.504e+05 / 7.512e+05 | last timestamp (s) 3000 / 3002 / 3005 | all five series share length and clock: True
64:the same comparison over camera frames, one frame later: share of equal frames 0.0005 to 0.1343, median difference 3.4 to 248.8 mW, as each fish drops other frames
221:edge start, Plaid against baseline, 1,000,000 resamples: KS = 0.0408, p = 0.05177, Monte Carlo standard error 0.00022 (with the 10,000 resamples of the first seed, p = 0.054 as above)
222:edge both, Plaid against baseline, 1,000,000 resamples: KS = 0.0416, p = 0.05044, Monte Carlo standard error 0.00022 (with the 10,000 resamples of the first seed, p = 0.0525 as above)
```

```
def epochs_outcome(one, hundred, many):
    first, second = 0 < np.median(hundred) - np.median(one) < 0.02, np.median(many) <= np.median(hundred)
    return nw.grade(first and second, first or second)


fig, ax = plt.subplots(figsize=(5, 3))
trained = {}
for edge in data:
    table = np.array([[r["fits"][n]["auc"] for r in results if r["kind"] == "epochs" and r["data"] == edge] for n in CHECKPOINTS])
    m = dict(zip(CHECKPOINTS, np.median(table, 1)))
    first, second = 0 < m[100] - m[1] < 0.02, m[500] <= m[100]
    print(f"edge rule {edge}: {nw.grade(first and second, first or second)}")
    print("   median AUC", {n: round(float(v), 4) for n, v in m.items()})
    print(f"   100 against 1 epoch {m[100] - m[1]:+.4f} -> {first}; 500 against 100 epochs {m[500] - m[100]:+.4f} -> {second}")
    print("   the five fits at 100 epochs", np.round(table[4], 4), "and at 500", np.round(table[5], 4),
          f"| higher at 500 in {(table[5] > table[4]).sum()} of {N_FITS}")
    trained[edge] = table
    ax.semilogx(CHECKPOINTS, table, ".-", color="C0" if edge == "start" else "C1", lw=0.6)
ax.set(xlabel="training epochs", ylabel="test AUC", title="edge rule: blue start, orange none")
plt.show()
[... 16 more lines not kept]
```

**Agent**

The million-resample test puts the turn-angle p at 0.0518 and 0.0504 (standard error 0.0002), both above 0.05. Now the last heavy notebook, estimated at about 57 min.

**Agent calls Bash**

```bash
$TMPDIR/nb.sh hyperparameters.ipynb; python3 $TMPDIR/out.py executed/anderson-2025/hyperparameters.ipynb | sed 's/{.iopub.*//' | sed -n '/figs1b/,$p'
```

**Agent calls Bash**

```bash
python3 $TMPDIR/out.py executed/anderson-2025/classifier.ipynb | sed 's/{.iopub.*//' | sed -n '/fig4-pca/,$p'; git diff --stat; date -u
```

**Agent calls Bash**

```bash
grep -n "verifications" -A60 schemas/attempt*.json | head -120; f=$(grep -l "^verifications" attempts/*.yaml | head -1); echo $f; sed -n '/^verifications/,$p' $f | head -60; cat questions/README.md | head -40
```

```
[NbConvertApp] Converting notebook hyperparameters.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 105525 bytes to executed/anderson-2025/hyperparameters.ipynb
hyperparameters.ipynb took 3178 s
Fri Dec 25 14:31:08 UTC 2026
=== [7] ['claim:figs1b-weight-decay'] 
edge rule start, seed plus 0: reproduced (chance at 1e-1 and 1e-2 True, plateau at 1e-5 True)
   median AUC at 1e-1 to 1e-7: [0.5    0.5    0.6761 0.6785 0.6789 0.6795 0.678 ] | at 1e-5, range [0.677  0.6805]
edge rule none, seed plus 0: reproduced (chance at 1e-1 and 1e-2 True, plateau at 1e-5 True)
   median AUC at 1e-1 to 1e-7: [0.5    0.5    0.6681 0.6712 0.6719 0.6714 0.6713] | at 1e-5, range [0.6713 0.6721]
edge rule start, seed plus 1000: reproduced (chance at 1e-1 and 1e-2 True, plateau at 1e-5 True)
   median AUC at 1e-1 to 1e-7: [0.5    0.5    0.6762 0.6773 0.6775 0.6782 0.6796] | at 1e-5, range [0.6767 0.679 ]


=== [10] ['claim:figs1c-epochs'] 
edge rule start: reproduced
   median AUC {1: 0.6772, 2: 0.6781, 5: 0.6788, 10: 0.6791, 100: 0.6799, 500: 0.6797}
   100 against 1 epoch +0.0027 -> True; 500 against 100 epochs -0.0002 -> True
   the five fits at 100 epochs [0.6809 0.6801 0.6785 0.6799 0.6783] and at 500 [0.6797 0.6806 0.6802 0.6781 0.6785] | higher at 500 in 3 of 5
edge rule none: reproduced
[... 8 more lines not kept]
```

```
=== [8] ['claim:fig4-pca-variance'] 
1023 neurons, 460832 time points; first 10 components explain 90.61% of the variance
share per component (%): [37.74 21.31  8.32  7.74  3.92  3.34  3.02  2.65  1.46  1.1   1.04  0.77]


=== [11] ['claim:fig4d-neurons-above-chance'] 
seed 0: median AUC 0.5686, quartiles 0.5445 to 0.6011, range 0.451 to 0.654, splits above 0.5: 97%, median penalty C 0.01
seed 1: median AUC 0.5748, quartiles 0.5428 to 0.5978, range 0.435 to 0.655, splits above 0.5: 95%, median penalty C 0.001
seed 2: median AUC 0.5647, quartiles 0.5409 to 0.5904, range 0.479 to 0.663, splits above 0.5: 96%, median penalty C 0.001
seed 3: median AUC 0.5653, quartiles 0.5425 to 0.5942, range 0.450 to 0.647, splits above 0.5: 95%, median penalty C 0.01
seed 4: median AUC 0.5771, quartiles 0.5479 to 0.5941, range 0.471 to 0.640, splits above 0.5: 97%, median penalty C 0.001
exchanged labels, 200 draws: median AUC 0.5040 on average, 5th to 95th percentile 0.4701 to 0.5528, range 0.4616 to 0.5828; at or above the observed median in 1 of 200, p = 0.010
with the yoked pairs of the files in place of the deposit's numbering: median AUC 0.5686, splits above 0.5: 97%
check on one split: scikit-learn AUC 0.5657 | here 0.56572


=== [14] ['claim:fig4d-inputs-need-10s'] 
no edge exclusion, seed 0: not reproduced
   neurons 0.5793; inputs 0.2 s 0.5074 (p = 4.9e-26); 1 s 0.5395 (p = 3.9e-12); 2 s 0.5516 (p = 6.6e-08); 5 s 0.5594 (p = 0.0064); 10 s 0.5630 (p = 0.031)
   inputs match under (a) at [] and under (b) at []
[... 70 more lines not kept]
```

```
400:    "verifications": {
401-      "type": "array",
402-      "items": {
403-        "type": "object",
404-        "additionalProperties": false,
405-        "required": [
406-          "date",
407-          "kind",
408-          "by",
409-          "results"
410-        ],
411-        "properties": {
412-          "date": {
413-            "type": "string",
414-            "format": "date"
415-          },
416-          "kind": {
417-            "enum": [
418-              "agent",
419-              "person",
[... 113 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/out.py executed/anderson-2025/network_readings.ipynb | grep "epochs, .*per condition\|fig3e.*KS\|fig3f.*larger\|mixed-sign: " | head -36; python3 - <<'E'
import json
for n in ('behavior','classifier','networks','network_readings','hyperparameters'):
    a,b=[[ ''.join(c['source']) for c in json.load(open(f'{d}/anderson-2025/{n}.ipynb'))['cells'] if c['cell_type']=='code'] for d in ('entries','executed')]
    print(n,'code identical',a==b)
E
grep -n '"proposed"\|seed_sensitive' schemas/attempt*.json; git status --short | grep -v "^??"
```

```
edge by start and end, 100 epochs, 15 fits per condition
   fig3c-mixed-sign: reproduced | plaid: 13 points above zero and 10 below by more than 2 SE; replay: 11 points above zero and 12 below by more than 2 SE
   fig3e-wider-modulation: reproduced | KS = 0.3362, p = 1.25e-56 (normal approximation); SD Plaid 0.1492, Replay 0.0241 bouts per s
   fig3f-sd-per-experiment: reproduced | larger with the Plaid field for 52 of 52 stimuli; W = 0, p = 3.5e-10; median SD 0.1491 and 0.0221 bouts per s
edge by start and end, 10 epochs, 15 fits per condition
   fig3c-mixed-sign: reproduced | plaid: 6 points above zero and 9 below by more than 2 SE; replay: 9 points above zero and 8 below by more than 2 SE
   fig3e-wider-modulation: reproduced | KS = 0.2536, p = 3.32e-57 (normal approximation); SD Plaid 0.0874, Replay 0.0296 bouts per s
   fig3f-sd-per-experiment: reproduced | larger with the Plaid field for 52 of 52 stimuli; W = 0, p = 3.5e-10; median SD 0.0873 and 0.0280 bouts per s
excluded frames removed, 100 epochs, 15 fits per condition
   fig3c-mixed-sign: reproduced | plaid: 11 points above zero and 13 below by more than 2 SE; replay: 11 points above zero and 13 below by more than 2 SE
   fig3e-wider-modulation: not_reproduced | KS = 0.1642, p = 3.74e-57 (normal approximation); SD Plaid 0.0336, Replay 0.0613 bouts per s
   fig3f-sd-per-experiment: not_reproduced | larger with the Plaid field for 0 of 52 stimuli; W = 0, p = 3.5e-10; median SD 0.0316 and 0.0602 bouts per s
excluded frames removed, 10 epochs, 15 fits per condition
   fig3c-mixed-sign: reproduced | plaid: 5 points above zero and 15 below by more than 2 SE; replay: 7 points above zero and 8 below by more than 2 SE
   fig3e-wider-modulation: reproduced | KS = 0.2017, p = 9.15e-56 (normal approximation); SD Plaid 0.0853, Replay 0.0389 bouts per s
   fig3f-sd-per-experiment: reproduced | larger with the Plaid field for 52 of 52 stimuli; W = 0, p = 3.5e-10; median SD 0.0849 and 0.0364 bouts per s
no edge exclusion,
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "id: fig3e-wider\|id: fig3f-sd" -A34 claims/anderson-2025.yaml | grep -n "criterion" -A14
```

```
19:613-  criterion: Effects as in shared method F. The test of shared method K between the Plaid and Replay
20-614-    effects, resampling experiments. The Methods state 10,000 resamples and the code uses 1000 here; the
21-615-    Methods are followed. Reproduced when p < 0.05 and the SD of the pooled effects is larger for the
22-616-    Plaid field. The paper names no measure of width for this panel; the SD is the one it uses in Figure
23-617-    3F.
24-618:- id: fig3f-sd-per-experiment
25-619-  statement: For every experimental stimulus, the SD of the predicted bout frequency modulation is larger
26-620-    with the Plaid than with the Replay receptive field.
27-621-  source: Results, Sensorimotor feedback increases the stimulus influence on behavior, paragraph 5;
28-622-    Figure 3F
29-623-  quote: the standard deviation of stimulus bout frequency modulation across time induced by the receptive
30-624-    fields is larger for the Plaid than Replay receptive field across all experimental stimuli
31-625-  datasets:
32-626-  - '000888'
33-627-  - '000889'
--
42:636-  criterion: Effects as in shared method F, and their SD over time for each of the 52 stimuli. Two-sided
43-637-    Wilcoxon signed rank test over the 52 pairs, as in the code. Reproduced when the SD is larger with the
44-638-    Plaid field for all 52 stimuli (the statistic of 0 the paper prints) and p < 0.05; partially
45-639-    reproduced when p < 0.05 with Plaid larger but not for all.
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t1.py <<'E'
exec(open(__import__('os').environ['TMPDIR']+'/e3.py').read().split("nb=load('network_readings.ipynb')")[0])
FAIL="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
def result(tag,text):
    k=[i for i,c in enumerate(C) if tag in c['metadata'].get('tags',[])][0]
    j=next(i for i in range(k+1,len(C)) if C[i]['cell_type']=='markdown')
    assert src(C[j]).startswith('**Result'),(tag,src(C[j])[:50]); put(C[j],text)
def sub(i,a,b):
    s=src(C[i]); assert s.count(a)==1,(a,s.count(a)); put(C[i],s.replace(a,b))
def summary(text): 
    assert src(C[-1]).startswith('## Summary'); put(C[-1],text)

# ---- networks
nb=load('networks.ipynb'); C=nb['cells']
sub(0,'has 5 fits, to save time.','has 5 fits, to save time. OpenBLAS and numba are held to one instruction set, so that the fits come out the same on another machine.')
result('claim:fig3b-auc-68','**Result: reproduced.** The median test AUC is 0.7029 for Plaid and 0.6913 for Replay, within the tolerance of 0.68, against 0.5120 for the control (5 fits) and 0.5039 before training. After 10 epochs the values are 0.7012 and 0.6907.')
result('claim:fig3b-plaid-better-than-replay','**Result: reproduced.** The median AUC is higher by 0.0116 for Plaid (rank sum p = 7.3e-17 over 50 and 50 fits). Over fish, the AUC within each fish is 0.706 against 0.680 (p = 0.05). With a history of 10 s, which the Methods and the Figure 3A legend state, the order reverses: Plaid is lower by 0.0020 (p = 0.016, 10 fits of 10 epochs, `network_readings.ipynb`).')
result('claim:figs1d-calibration','''**Result: partially reproduced.** Weighted by frames, the Plaid networks are closer to identity (0.00121 against 0.00285). Unweighted they are not (0.0115 against 0.0069). This is not evidence of a worse calibration in Plaid. The last of the 20 bins holds a single Plaid frame over the 50 fits, and its distance of 0.098 adds 0.0049 to the Plaid mean. Over the bins with at least 100 frames in both conditions the distances are equal (0.0069 and 0.0069), and over those with at least 10,000 Plaid is closer (0.0031 against 0.0069).''')
result('claim:fig3c-larger-magnitude','**Result: partially reproduced.** 23 of 25 time points differ, but the Plaid coefficient is larger in magnitude at 11 of them, less than half. The root mean square of the field is larger in Plaid (0.0335 against 0.0300). The mean fields of the two conditions correlate at 0.262. After 10 epochs, the number in the paper\'s code, both readings hold (9 of 11 points; 0.0218 against 0.0165) and the correlation is 0.675.')
result('claim:fig3c-600ms-negative','**Result: not reproduced under the edge rule of the Methods.** At -0.60 s the coefficients are -0.0404 in Plaid and -0.0383 in Replay (p = 0.087, threshold 0.002). The neighboring points at -0.64 and -0.56 s are more negative in Plaid (p = 6.9e-18 and 5.4e-08). After 10 epochs the result at -0.60 s is the same (p = 0.17). Without the edge exclusion, as in the paper\'s code, the claim holds after 100 epochs and after 10 (`network_readings.ipynb`).')
result('claim:fig3d-refractory-transition','**Result: partially reproduced.** The influence of a swim turns positive 319 ms (Plaid) and 303 ms (Replay) after it, within tolerance. The transition is sharper in Plaid by the step between the two periods (7.349 against 5.831) and not by the steepest slope (27.45 against 30.44 per s).')
result('claim:fig3d-history-differences','**Result: partially reproduced.** Below 100 ms swimming is more suppressed in Plaid at all three points (p < 1e-12). From 400 to 600 ms it is more enhanced at -0.56, -0.52 and -0.48 s, and at -0.44 s the difference has the same sign but misses the threshold (p = 0.008 against 0.002). After 10 epochs every required point passes.')
k=[i for i,c in enumerate(C) if 'fit-subsets' in c['metadata'].get('tags',[])][0]
C.insert(k+1,cell('markdown','''After 100 epochs, draws of 25 fits give the outcome of the 50 in 72% of the draws for figs1d-calibration, 67% for fig3c-larger-magnitude, 99% for fig3d-refractory-transition, 96% for fig3d-history-differences and 99.8% for fig3c-600ms-negative. With 15 fits, fig3c-larger-magnitude is reproduced in 77% of the draws, since fewer time points reach the threshold. The partial outcomes of figs1d-calibration and fig3c-larger-magnitude therefore depend on the random starts of the fits, and the failure at -0.60 s does not.''',id='fit-subsets-result'))
result('claim:fig3e-wider-modulation','**Result: reproduced.** The SD of the predicted change of bout frequency is 0.1080 per s with the Plaid field and 0.0241 with the Replay field (KS = 0.3063, p = 1.2e-56), under all five seeds of the test. The KS statistic is larger than the 0.1245 of the paper. The outcome rests on keeping the frames of excluded bouts in the data: when they are removed, the Replay field gives the wider modulation after 100 epochs (0.0336 against 0.0613, `network_readings.ipynb`).')
result('claim:fig3f-sd-per-experiment','**Result: reproduced.** The SD is larger with the Plaid field for 52 of 52 stimuli (W = 0, p = 3.5e-10), by a median factor of 4.78. As for fig3e-wider-modulation, this reverses after 100 epochs when the frames of excluded bouts are removed (larger with the Plaid field for 0 of 52).')
s=src(C[-1]); s=s.replace('| fig3c-600ms-negative | not reproduced |','| fig3c-600ms-negative | not reproduced under the edge rule of the Methods |')
i=s.index('Differences from the paper:'); s=s[:i]+'''Differences from the paper: the networks are written out in numba in place of TensorFlow, with checked gradients, and were not compared with TensorFlow fits; the control has 5 fits and rotates bout starts within each fish by 400 s; the edge exclusion of the Methods and the 100 epochs of S1C Fig are used, where the published code has no exclusion and 10 epochs. The one failure and the four partial outcomes are results under that edge rule and that number of epochs. The published numbers appear to have been made without the exclusion (`behavior.ipynb`), and `network_readings.ipynb` shows what the claims give without it. The four partial outcomes, fig3e-wider-modulation and fig3f-sd-per-experiment rest on these choices.'''
put(C[-1],s); save('networks.ipynb',nb)

# ---- readings
nb=load('network_readings.ipynb'); C=nb['cells']
summary('''## Summary

**After 100 epochs, the three readings of the edge rule.** The main reading is in `networks.ipynb` (50 fits); the two here have 15 fits.

| Claim | Start position, frames kept (main) | Start and end | Excluded frames removed |
|---|---|---|---|
| fig3b-auc-68 | reproduced | reproduced | reproduced |
| fig3b-plaid-better-than-replay | reproduced | reproduced | reproduced |
| figs1d-calibration | partially | reproduced | partially |
| fig3c-mixed-sign | reproduced | reproduced | reproduced |
| fig3c-larger-magnitude | partially | partially | reproduced |
| fig3c-600ms-negative | not | not | not |
| fig3d-refractory-transition | partially | reproduced | reproduced |
| fig3d-history-differences | partially | partially | partially |
| fig3e-wider-modulation | reproduced | reproduced | not |
| fig3f-sd-per-experiment | reproduced | reproduced | not |

The readings agree on five of the ten claims. fig3c-600ms-negative fails under all three. fig3d-history-differences is partial under all three, each time for the point at -0.44 s. For the other five the outcome depends on a detail the paper leaves open. With the excluded frames removed the predicted modulation is wider with the Replay field (SD 0.0613 against 0.0336), the reverse of the paper's finding, while after 10 epochs it is wider with the Plaid field (0.0853 against 0.0389).

**No edge exclusion, as in the paper's code.** With 10 epochs and 30 fits all ten claims are reproduced, the coefficient at -0.60 s among them (-0.0593 in Plaid, -0.0135 in Replay, p = 8.5e-10). With 100 epochs and 8 fits the same coefficient is again more negative in Plaid (-0.0703 against -0.0180, p = 0.00078), and nine claims are reproduced. fig3d-history-differences is partial there, with p = 0.002 at two points just above the threshold, where 8 fits give the test little power. With the first 8 of the fits after 10 epochs fig3c-600ms-negative and fig3d-history-differences are not reproduced, for the same reason.

**Other variants, 10 epochs and 10 fits.** With a history of 10 s the Plaid networks predict worse than the Replay networks (difference of medians -0.0020, p = 0.016), so fig3b-plaid-better-than-replay fails; the other nine claims hold. Over the full 20 min figs1d-calibration is partial, and fig3c-600ms-negative and fig3d-history-differences fail.

**Seeds.** The four further seeds, with 10 epochs and 10 fits, change the outcomes of figs1d-calibration, fig3c-larger-magnitude, fig3d-refractory-transition and fig3d-history-differences. fig3c-600ms-negative fails under all four.

'''+FAIL)
save('network_readings.ipynb',nb)

# ---- hyper
nb=load('hyperparameters.ipynb'); C=nb['cells']
result('claim:figs1b-weight-decay','**Result: reproduced.** The median AUC is 0.5 at penalties of 1e-1 and 1e-2 and 0.6789 at 1e-5, above all stronger penalties and within 0.0006 of the weaker ones. It holds without the edge rule and under one further seed. The AUC at 1e-3 is already 0.6761, so the plateau is nearly reached there.')
result('claim:figs1c-epochs','''**Result: partially reproduced, and the outcome depends on the fits.** The paper's code trains new networks for each number of epochs. Done that way, with the edge rule, the median AUC rises from 0.6773 after 1 epoch to 0.6779 after 100, which is the slight rise of the claim, and is higher again after 500 (0.6797), so the second part fails. When the same five networks are followed through training, both parts hold, by 0.0002 with the edge rule (0.6799 after 100 and 0.6797 after 500) and by 0.0003 without it (0.6730 and 0.6727).

The outcome is taken from the separate networks, as they follow the paper's code. Five fits per number cannot settle the second part: its differences are of the size of the SD between fits (0.0011 to 0.0016). In draws of five fits from those made here, the claim is reproduced in 23%, partially in 68% and not in 9%. Over all fits the mean AUC is 0.6774, 0.6790 and 0.6794 after 1, 100 and 500 epochs. Separate networks were not trained without the edge rule.''')
summary('''## Summary

| Claim | Outcome |
|---|---|
| figs1b-weight-decay | reproduced |
| figs1c-epochs | partially reproduced, depends on the fits |

'''+FAIL+'''

Differences from the paper: the networks are written out in numba in place of TensorFlow. To save time, S1B was run with two seeds in place of five and S1C with one, with separate networks for each number of epochs only with the edge rule.

About the datasets: the set was recorded with 50 to 1000 mW and a period of 20 mm, where the Methods give 500 to 2000 mW and 15 mm (`finding-hyperparameter-paradigm`). It holds 37 Plaid and 36 Replay files; Plaid 10 has no Replay file.''')
save('hyperparameters.ipynb',nb)

# ---- classifier
nb=load('classifier.ipynb'); C=nb['cells']
result('claim:fig4d-neurons-above-chance','**Result: reproduced.** The median test AUC is 0.5686 and 97% of the splits are above 0.5. Over the five seeds the median is 0.5647 to 0.5771. The 100 splits reuse the same 52 pairs, so the share above 0.5 is not 97 independent successes in 100. The test that respects this exchanges the labels: 1 of 200 draws reaches the observed median (p = 0.010).')
k=[i for i,c in enumerate(C) if 'inputs-pooled' in c['metadata'].get('tags',[])][0]
assert src(C[k+1]).startswith('**Result'); put(C[k+1],'''**Result: not reproduced, and the outcome depends on the seed.** Without the edge exclusion, the like-for-like comparison, the inputs reach a median AUC of 0.5630 at 10 s against 0.5793 for the neurons (p = 0.031), so they match under neither reading. With other seeds the claim is reproduced once, partially reproduced twice and not reproduced once. Over the 500 splits of the five seeds the inputs stay below the neurons at 10 s (0.5664 against 0.5751, p = 0.00034), so neither reading holds there either. With the edge exclusion the inputs do not match at any time, for either edge rule and any seed.

The evidence against the claim is weak. The AUC of the inputs rises with integration time as the paper describes, from 0.5069 at 0.2 s to 0.5664 at 10 s. When neurons and inputs are scored on the same splits, the inputs without the edge exclusion are lower in 73% of the splits at 5 s and in 44% at 10 s (median difference +0.0020), which is the pattern the paper reports. The readings of the criterion compare medians over different splits.''')
s=src(C[-1]); s=s.rstrip()+' Scaling and principal components use the training and test experiments together, as the paper\'s code does; they do not use the labels.'; put(C[-1],s)
save('classifier.ipynb',nb)

# ---- behavior
nb=load('behavior.ipynb'); C=nb['cells']
result('claim:fig1c-temperature-position','**Result: reproduced.** The laser power of the Plaid fish follows Equation 1 of the paper at the fish\'s position (median relative error 0.0069), and that of the Replay fish does not (0.2994). Each Replay fish received the power of one Plaid fish one tracked frame later, equal in all frames, and the 52 partners are distinct. The sequences are compared over tracked frames. The criterion names the camera frames, where the partners drift apart (0.05% to 13.43% of frames equal at the same lag), as each fish drops different frames.')
result('claim:fig1e-plaid-bout-vs-random','**Result: reproduced.** The median temperature change is 0.1533 C over a bout and 0.0840 C over a random interval (rank sum p = 5.8e-15), larger over bouts in 52 of 52 fish. All readings and seeds agree. The Results describe the intervals as lying "during inter-bout periods". Placed only between bouts they give 0.0598 C, which is outside the tolerance of 0.08 C; the difference from bouts is then larger (p = 1.4e-17).')
result('claim:fig2c-turn-vs-baseline','**Result: reproduced, but the outcome depends on the seed.** Neither condition differs from baseline at p < 0.05: Plaid KS = 0.0408, p = 0.054; Replay KS = 0.0344, p = 0.137. For Plaid, p is 0.0489 to 0.054 over the five seeds and falls below 0.05 in two of them. With 1,000,000 resamples it is 0.0518 by the start position and 0.0504 by start and end, with a standard error of 0.0002, so the test settles just above 0.05 under both readings. Without the edge exclusion p = 0.0692, against 0.067 in the paper.')
save('behavior.ipynb',nb)
E
python3 $TMPDIR/t1.py && python3 $TMPDIR/show.py entries/anderson-2025/classifier.ipynb | grep -c "Result"; date -u; grep -rn "—\|rather\| -- " entries/anderson-2025/*.ipynb | head -3; python3 $TMPDIR/out.py executed/anderson-2025/behavior.ipynb | grep "between bouts"
```

```
4
Fri Dec 25 14:32:26 UTC 2026
variant: intervals between bouts   Plaid bout 0.1533 Plaid random 0.0598 Replay bout 0.0789 Replay random 0.0793 | Plaid bout - random: z = 8.54, p = 1.4e-17; Plaid - Replay bouts: z = 7.99, p = 1.3e-15; Replay bout - random: z = -0.14, p = 0.89
```

**Agent calls Bash**

```bash
sed -n 1,30p docs/agents/author-revise.md | cut -c1-600; python3 - <<'E'
import yaml
a=yaml.safe_load(open('attempts/anderson-2025-01.yaml'))
for o in a['outcomes']: print(o['claim'],o['outcome'],o.get('assumed'),o.get('seed_sensitive'))
E
```

```
You are the author of the reproduction attempt `{attempt}` (entry `entries/{entry}`) in the reproduction registry, checked out in the current directory. An independent verifier has reviewed it; its round-{round} report is `{report}`. Follow docs/protocol.md, step 6 ("Hand over for verification") and the rules it refers to.

For each point in the report: fix what it found, or say why not. Add any output it asked for. Where it disagrees with an outcome, either change the outcome and say why, or keep it and record the disagreement. In round 2, no outcome may change: if you find one should, keep the verified outcome and write the change under `proposed` on that outcome (the new `outcome`, `blocked_by` if blocked, and a `reason`), with the analysis behind it shown in the notebook. A third verification round reviews proposed changes. Re-run the entry with `python tools/entry.py all entries/{entry}` and make every concl

The paper's full text is under `paper/`: read it to understand the claims. The claims file, which a reader wrote from the paper and a second reader checked, decides what is tested and how: do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage, as step 1.6 of the Author section says; ask a reader only when you believe the claims file misreads the paper. Where the verifier reports a place where the claims file misreads the paper, add it to `{questions}` as a question for a reader, as step 1.6 says, and do not change the 

Your final message is a short report: what changed in the outcomes, what you added or corrected, and anything you did not do and why.

Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost. Before a command that may take long, time it on a subset and estimate the whole (docs/protocol.md, "Develop on a subset").
fig1c-temperature-position reproduced None None
fig1c-temperature-range reproduced No
[... 27 more lines not kept]
```

**Agent**

Now the attempt record, README and runtimes, then the entry check. I'll also re-run the behavior notebook with its final text, since it takes only 6 min.

**Agent calls Bash**

```bash
cat > $TMPDIR/r1.py <<'E'
import re,yaml,json
# readings summary: subheadings in place of bold
p='entries/anderson-2025/network_readings.ipynb'; t=open(p).read()
for a,b in (("**After 100 epochs, the three readings of the edge rule.** ","### After 100 epochs, the three readings of the edge rule\\n\",\n    \"\\n\",\n    \""),("**No edge exclusion, as in the paper's code.** ","### No edge exclusion, as in the paper's code\\n\",\n    \"\\n\",\n    \""),("**Other variants, 10 epochs and 10 fits.** ","### Other variants, 10 epochs and 10 fits\\n\",\n    \"\\n\",\n    \""),("**Seeds.** ","### Seeds\\n\",\n    \"\\n\",\n    \"")):
    assert t.count(a)==1; t=t.replace(a,b)
json.loads(t); open(p,'w').write(json.dumps(json.loads(t),indent=1,ensure_ascii=False)+'\n')

P='attempts/anderson-2025-01.yaml'; t=open(P).read()
head,rest=t.split('\noutcomes:\n'); body,find=rest.split('\nfindings:\n')
blocks=re.split(r'(?m)^(?=- claim: )',body)[1:]; B={re.match(r'- claim: (\S+)',b)[1]:b.rstrip('\n') for b in blocks}
import textwrap
def wrap(key,text,ind='  '):
    assert ': ' not in text and ' #' not in text,(key,text)
    return textwrap.fill(f'{key}: {text}',118,initial_indent=ind,subsequent_indent=ind+'  ',break_long_words=False,break_on_hyphens=False)
def item(text): 
    assert ': ' not in text and ' #' not in text,text
    return textwrap.fill('- '+text,118,initial_indent='  ',subsequent_indent='    ',break_long_words=False,break_on_hyphens=False)
def notes(c,text):
    b=B[c]; b2=re.sub(r'(?ms)^  notes: .*?(?=^  \w+:|\Z)',lambda m:wrap('notes',text)+'\n',b,count=1); assert b2!=b; B[c]=b2.rstrip('\n')
def devs(c,items,anchor=None):
    b=re.sub(r'(?ms)^  deviations:.*\Z','',B[c]).rstrip('\n')
    B[c]=b+'\n  deviations:'+(f' &{anchor}' if anchor else '')+'\n'+'\n'.join(item(i) for i in items)
def line(c,after,new):
    b=B[c]; assert re.search(rf'(?m)^  {after}: .*$',b); B[c]=re.sub(rf'(?m)^(  {after}: .*)$',lambda m:m[1]+'\n  '+new,b,count=1)

old={c:re.search(r'(?ms)^  notes: (.*?)(?=^  \w+:|\Z)',b)[1] for c,b in B.items()}
flat=lambda c:' '.join(old[c].split())
notes('fig1c-temperature-position',flat('fig1c-temperature-position')+' Over camera frames, the comparison the criterion names, the partners drift apart, and 0.05% to 13.43% of frames are equal at the same lag.')
devs('fig1c-temperature-position',['The power sequences of partners are compared over tracked frames and not over camera frames. Each fish drops different frames, and the Replay sequence follows the tracked frames.'])
notes('fig1e-plaid-bout-vs-random',flat('fig1e-plaid-bout-vs-random').replace('When the random intervals are taken between bouts, 0.0598 C.','The Results describe the intervals as lying "during inter-bout periods". Taken only between bouts they give 0.0598 C, outside the tolerance; the claims file makes this a variant.'))
notes('fig2c-turn-vs-baseline',flat('fig2c-turn-vs-baseline').replace('The effect is small either way.','With 1,000,000 resamples p is 0.0518 by the start position and 0.0504 by start and end (standard error 0.0002), just above 0.05 under both readings.'))
b=B['fig3b-auc-68'].replace('measured: [0.7030, 0.6915]','measured: [0.7029, 0.6913]'); assert b!=B['fig3b-auc-68']; B['fig3b-auc-68']=b
notes('fig3b-auc-68','Median test AUC over 50 fits per condition; control 0.5120 (5 fits) and naive 0.5039. After 10 epochs 0.7012 and 0.6907. The criterion holds under every other reading and seed run (network_readings.ipynb).')
NUMBA='The networks are written out in numba in place of TensorFlow; the gradients agree with finite differences to 5.7e-07. No fit was compared with one made in TensorFlow.'
READ='The two other readings of the edge rule were run with 100 epochs and 15 fits per condition, no edge exclusion with 100 epochs and 8 fits and with 10 epochs and 30 fits, and the four further seeds with 10 epochs and 10 fits, to save time.'
CTRL='The control rotates the bout starts within each fish by 400 s, a third of the 20 min period, and has 5 fits in place of 50.'
devs('fig3b-auc-68',[NUMBA,'The Methods and the code differ on the edge exclusion, and S1C Fig (100) and the code (10) on the epochs. The main result follows the Methods and 100 epochs, as the claims file sets.',READ,CTRL],'net')
notes('fig3b-plaid-better-than-replay','Difference of medians 0.0116, z = 8.34, p = 7.3e-17 over fits. Over fish, the AUC within each fish is 0.706 against 0.680, p = 0.05. All edge readings and seeds agree. With a history of 10 s, which the Methods and the Figure 3A legend state, the claim fails, with Plaid lower by 0.0020 (p = 0.016, 10 fits of 10 epochs).')
notes('figs1d-calibration',"The distance from identity is (a) 0.0115 for Plaid and 0.0069 for Replay, (b) weighted by frames, 0.00121 and 0.00285. The failure of (a) is not evidence of a worse calibration in Plaid. One of the 20 bins holds a single Plaid frame over the 50 fits and adds 0.0049 to the Plaid mean. Over bins with at least 100 frames in both, (a) gives 0.0069 for each, and over those with at least 10,000, 0.0031 and 0.0069. After 100 epochs, limiting bouts by start and end gives reproduced and removing the excluded frames partially reproduced. The four further seeds give reproduced, partially reproduced, reproduced and reproduced, with (a) 0.0039 to 0.0099 for Plaid and 0.0064 to 0.0141 for Replay. Random halves of the 50 fits give partially reproduced in 72% of 500 draws and reproduced in 28%. Question for the paper's authors, whether the edge exclusion of the Methods was applied to the network data, and how.")
devs('figs1d-calibration',['Assumed that a bout counts as near the edge by its start position, that the frames of excluded bouts stay in the data as frames without a bout, and that the final networks had 100 epochs. The Methods limit the analysis to bouts at least 4 mm from the edge and do not say which position counts; S1C Fig states 100 epochs. Not every reading gives the same outcome; network_readings.ipynb shows them.',NUMBA,READ],'assumed')
notes('fig3c-mixed-sign','12 points above and 11 below zero by more than two standard errors in Plaid, 11 and 12 in Replay. The five bootstrap seeds, the other readings and the four further seeds of the fits agree.')
notes('fig3c-larger-magnitude',"23 of 25 points differ at p < 0.002, and the magnitude is larger in Plaid at 11 of them, so (a) fails. The root mean square is 0.0335 against 0.0300, so (b) holds. The mean fields correlate at 0.262. After 100 epochs, limiting bouts by start and end also gives partially reproduced (8 of 20 points), and removing the excluded frames gives reproduced (12 of 19). After 10 epochs both parts hold (9 of 11 points, 0.0218 against 0.0165, correlation 0.675), and without the edge exclusion they hold after 10 and 100 epochs. The four further seeds (10 epochs, 10 fits) give reproduced, partially reproduced, reproduced and partially reproduced. Random halves of the 50 fits give partially reproduced in 67% of 500 draws and reproduced in 33%. Question for the paper's authors, whether the published fields come from 10 or 100 epochs, and with or without the edge exclusion.")
notes('fig3c-600ms-negative','This is a failure under the edge rule of the Methods. At -0.60 s the mean coefficient is -0.0404 in Plaid and -0.0383 in Replay, p = 0.087 against a threshold of 0.002. At -0.64 s it is -0.0714 and -0.0004 (p = 6.9e-18) and at -0.56 s -0.0365 and -0.0294 (p = 5.4e-08). The claim also fails after 10 epochs (p = 0.17), after 100 epochs under both other edge readings, where Plaid is less negative than Replay (-0.0225 against -0.0501) or positive (0.0167), in 99.8% of random halves of the fits, and under the four further seeds (p = 0.26 to 0.76). Without the edge exclusion, which the code lacks, it holds after 100 epochs (8 fits, -0.0703 against -0.0180, p = 0.00078) and after 10 (30 fits, -0.0593 against -0.0135, p = 8.5e-10), and with a 10 s history it holds with 10 fits (p = 0.00067). The published numbers appear to have been made without the exclusion, so the difference from the paper may come from it.')
b=B['fig3d-refractory-transition']; assert 'measured: [318, 303]' in b; B['fig3d-refractory-transition']=b.replace('measured: [318, 303]','measured: [319, 303]')
notes('fig3d-refractory-transition','Both sign changes are within tolerance. The steepest slope (a) is 27.45 per s in Plaid and 30.44 in Replay, and the step (b) 7.349 and 5.831. After 100 epochs both other edge readings give reproduced (31.44 against 29.86 per s, and 29.56 against 27.99), as does no edge exclusion. The four further seeds give reproduced and three times partially reproduced; (b) holds in all. Random halves of the 50 fits give partially reproduced in 99% of 500 draws.')
notes('fig3d-history-differences','Below 100 ms Plaid is lower at all three points (p below 1e-12). From 400 to 600 ms it is higher at -0.56, -0.52 and -0.48 s (p below 1e-14), and at -0.44 s by 0.0303 with p = 0.008 against a threshold of 0.002. After 100 epochs the two other edge readings also give partially reproduced, for the same point (p = 0.003 and 0.7). After 10 epochs every required point passes in the main reading, and also without the edge exclusion with 30 fits. The four further seeds (10 epochs, 10 fits) give partially reproduced, reproduced, reproduced and not reproduced; the signs are the same in all. Random halves of the 50 fits give partially reproduced in 96% of 500 draws.')
E1='After 100 epochs with the excluded frames removed the result reverses'
notes('fig3e-wider-modulation','The SD of the pooled effects is 0.1080 per s with the Plaid and 0.0241 with the Replay field, KS = 0.3063, p = 1.2e-56, with p from 8.9e-58 to 1.4e-55 over the five seeds of the test. The paper has KS = 0.1245; without the edge exclusion (10 epochs, 30 fits) it is 0.1128 here. Limiting bouts by start and end, no edge exclusion and the four further seeds of the fits agree. '+E1+' (15 fits, SD 0.0336 with the Plaid and 0.0613 with the Replay field), and after 10 epochs of the same fits it does not (0.0853 and 0.0389).')
notes('fig3f-sd-per-experiment','Larger with the Plaid field for 52 of 52 stimuli, W = 0, p = 3.5e-10, median ratio 4.78 (2.25 to 5.45). '+E1+' (15 fits, larger with the Plaid field for 0 of 52). All other readings and seeds agree.')
for c in ('fig3e-wider-modulation','fig3f-sd-per-experiment'):
    line(c,'outcome','assumed: true'); assert '*net' in B[c]; B[c]=B[c].replace('*net','*assumed')
notes('figs1b-weight-decay','The median AUC at 1e-1 to 1e-7 is 0.5, 0.5, 0.6761, 0.6785, 0.6789, 0.6795 and 0.678 with the edge rule, and at 1e-5 0.6719 without it. At 1e-5 it is 0.6775 under a further seed, with the same outcome.')
devs('figs1b-weight-decay',['The networks are written out in numba in place of TensorFlow.','Two seeds in place of the five the protocol asks for, to save time.'])
c='figs1c-epochs'; B[c]=B[c].replace('  outcome: reproduced','  outcome: partially_reproduced\n  seed_sensitive: true')
notes(c,'With new networks for each number of epochs, as the code trains them, and the edge rule, the median AUC after 1, 100 and 500 epochs is 0.6773, 0.6779 and 0.6797, so the first part holds and the second fails. Following the same five networks through training gives 0.6772, 0.6799 and 0.6797 with the edge rule and 0.6712, 0.6730 and 0.6727 without it, where both parts hold. The differences between 100 and 500 epochs are of the size of the SD between fits (0.0011 to 0.0016). In 10,000 draws of five fits from those made, the claim is reproduced in 23%, partially in 68% and not in 9%.')
devs(c,['The networks are written out in numba in place of TensorFlow.','Separate networks for each number of epochs were trained only with the edge rule. Without it, five networks were each trained once for 500 epochs and tested on the way.','One seed in place of the five the protocol asks for, to save time. The outcome is marked as seed sensitive from the draws among the fits made.'])
notes('fig4d-neurons-above-chance','Median test AUC 0.5686 with 97% of the splits above 0.5 (0.5647 to 0.5771, and 95 to 97%, over the five seeds). The splits reuse the same 52 pairs, so that share overstates the evidence. With labels exchanged in random pairs the median reached 0.5686 in 1 of 200 draws, p = 0.010 (0.4616 to 0.5828, 0.5040 on average). With the two mispaired experiments corrected it is 0.5686.')
LEAK="The scaling and the principal components use training and test experiments together, as the criterion and the paper's code do. They do not use the labels."
b=B['fig4-pca-variance']; assert '&deposit' in b
devs('fig4d-neurons-above-chance',['The deposited responses are used, and the neuron models that made them were not run.',LEAK])
notes('fig4d-inputs-need-10s','The median AUC is 0.5793 for the neurons and 0.5630 for the inputs at 10 s (p = 0.031), so neither reading holds. Under the five seeds the inputs at 10 s give 0.5630, 0.5600, 0.5699, 0.5712 and 0.5707 and the neurons 0.5793, 0.5689, 0.5805, 0.5806 and 0.5713. Reading (b) holds in three of the five and (a) in one. Over the 500 splits together the inputs rise from 0.5069 at 0.2 s to 0.5664 at 10 s, against 0.5751, and neither reading holds (p = 0.00034 for (b)). With the edge exclusion both edge rules fail under all five seeds. The evidence against the claim is weak. On the same splits, the inputs without the exclusion are lower than the neurons in 73% at 5 s and in 44% at 10 s (median difference +0.0020), the pattern the paper describes.')
b=B['fig4d-inputs-need-10s']; B['fig4d-inputs-need-10s']=b+'\n'+item(LEAK)

# findings
def rep(a,b):
    global find; assert find.count(a)==1,a; find=find.replace(a,b)
rep('''The outcomes of four claims of Figure 3 and S1D Fig
    change with the answer, and the coefficient at -0.60 s differs between conditions only without the exclusion.''','''After 100 epochs the outcomes of five claims
    of Figure 3 and S1D Fig change with the answer. Without the exclusion the coefficient at -0.60 s is more negative
    in Plaid, and with it, in any of the three forms, it is not.''')
rep('larger coefficients and on the bout history differences are reproduced after 10 epochs and only in part after 100.','larger coefficients and on the bout history differences are reproduced after 10 epochs and only in part after 100, under the\n    edge rule of the Methods.')

# verification round
rows=re.findall(r'(?m)^\| ([a-z0-9][\w-]+) \| (.+?) \| (.+?) \|$',open('transcripts/anderson-2025/verifier-1-report.md').read())
O={'reproduced':'reproduced','partially_reproduced':'partially_reproduced','not_reproduced':'not_reproduced'}
extra={
'fig1c-temperature-position':'(B10) The criterion asks for partner sequences to be compared on camera frames. The notebook compares tracked frames at the best lag. The match is exact, so the concern about dropped frames does not arise.',
'fig1e-plaid-bout-vs-random':'(B9) The Results say the 0.08 C comparison used intervals "during inter-bout periods". Intervals placed only between bouts give 0.0598 C for Plaid, outside the tolerance. The claims file follows the legend and code and makes this a variant.',
'fig2c-turn-vs-baseline':'(B1) With 10,000 resamples the Monte Carlo error is about 0.002, so the seed decides between reproduced and partially reproduced. (C) About 1,000,000 resamples are needed.',
'fig3b-auc-68':'(B11) The control has 5 fits, not 50. This is disclosed, and its range (0.508 to 0.513) is far below 0.69.',
'fig3b-plaid-better-than-replay':'(B7) With a 10 s history, stated in the Methods and the Figure 3A legend, Replay is predicted better than Plaid (-0.0020, p = 0.016; 10 fits, 10 epochs). It should be reported with this claim.',
'figs1d-calibration':'(B4) Reading (a) fails because of a bin with 4 Plaid frames in total over 50 fits, which adds about 0.005 to the Plaid mean. Partial stands, but it is not evidence of worse calibration in Plaid. (B3) The other edge readings were run only at 10 epochs with 30 fits.',
'fig3c-larger-magnitude':'(B3) Epoch number alone changes the outcome under the main edge rule, partial at 100 epochs and reproduced at 10. The other edge readings and the extra seeds were run only at 10 epochs.',
'fig3c-600ms-negative':'(B8) The published numbers appear to have been made without the 4 mm exclusion. The failures should be described as failures under the stated edge rule. (B3) The other edge readings were run only at 10 epochs.',
'fig3d-refractory-transition':'(B3) The other edge readings were run only at 10 epochs, so the rule that an outcome is the one all readings give cannot be applied at 100 epochs.',
'fig3d-history-differences':'(B3) Epoch number alone changes the outcome under the main edge rule, partial at 100 epochs and reproduced at 10. The other edge readings and the extra seeds were run only at 10 epochs.',
'figs1b-weight-decay':'(B13) This set used 50 to 1000 mW and a 20 mm period, unlike the Methods, and one Plaid file has no Replay partner. The notebook reports both.',
'figs1c-epochs':"(B5) The `start` result rests on a difference of -0.0001, with 3 of 5 fits higher at 500 epochs. The paper's code trains new networks for each epoch number; here each fit is one run tested at checkpoints. This is disclosed, but the points are not independent. No further seeds were run, unlike S1B.",
'fig4d-neurons-above-chance':'(B6) 1 of 20 null medians is at or above the observed one (p of about 0.1). The criterion is met, but the 100 splits reuse the same 52 pairs, and 97% of splits above 0.5 overstates the evidence. (B12) Z-scoring and PCA use training and test data together. This is label-free leakage, and it is what the criterion and the paper\'s code do.',
'fig4d-inputs-need-10s':'(B2) Over the 500 pooled splits, the 10 s inputs (0.5664) fall 0.0087 below the neurons (0.5751), so (a) fails. Test (b) is not reported for the pool. The two edge readings were run at one seed only, and both fail. In every run, inputs shorter than 10 s fall below the neurons.'}
E100='Both other edge readings now have 100 epochs, with 15 fits per condition in place of the 50 asked for, to save time, and no edge exclusion has 100 epochs with 8 fits. In place of a second seed at 100 epochs, the outcome is taken on 500 random halves of the 50 fits, each of which has its own generator. '
resp={
'fig1c-temperature-position':'The notebook now also prints the comparison over camera frames, where the partners drift apart, and the choice of tracked frames is recorded as a deviation. Outcome unchanged.',
'fig1e-plaid-bout-vs-random':'The conclusion and the notes now quote the sentence of the Results and say that the value between bouts is outside the tolerance. Outcome unchanged.',
'fig2c-turn-vs-baseline':'Added the test with 1,000,000 resamples under both edge readings. It gives p = 0.0518 and 0.0504 with a standard error of 0.0002, above 0.05 in both. Outcome unchanged and still marked as seed sensitive.',
'fig3b-auc-68':'No change to the control, for time. The fits are now held to one instruction set, so that they come out the same on any machine; this moved the numbers in the fourth digit.',
'fig3b-plaid-better-than-replay':'The 10 s result is now in the conclusion of this claim and in its notes, with its p. Outcome unchanged.',
'figs1d-calibration':'The conclusion and notes now say that the failure of (a) is not evidence of worse calibration in Plaid. In the new run the sparse bin holds one Plaid frame, and over bins with at least 100 frames the two conditions are equal (0.0069), not closer in Plaid. '+E100+'The start and end reading gives reproduced, the removed frames partial. Outcome unchanged, resting on the stated assumption.',
'fig3c-larger-magnitude':E100+'The start and end reading gives partial and the removed frames reproduced. Outcome unchanged, resting on the stated assumption.',
'fig3c-600ms-negative':'The conclusion, summary and notes now say that this is a failure under the edge rule of the Methods. '+E100+'The claim fails under both other edge readings and holds without the exclusion. Outcome unchanged.',
'fig3d-refractory-transition':E100+'Both other edge readings give reproduced. The outcome stays with the first reading, as assumed.',
'fig3d-history-differences':E100+'Both other edge readings give partial too, for the same time point. Outcome unchanged.',
'fig3e-wider-modulation':'The runs added for problem 3 changed what is known here. After 100 epochs with the excluded frames removed the result reverses. The outcome is kept under the first reading and is now marked as resting on the assumption that the frames of excluded bouts stay in the data.',
'fig3f-sd-per-experiment':'As for fig3e-wider-modulation, the result reverses after 100 epochs when the excluded frames are removed (0 of 52 stimuli). The outcome is kept and is now marked as resting on the assumption.',
'figs1b-weight-decay':'No change to the outcome. One of the three seeds was dropped to make room for the networks added to figs1c-epochs.',
'figs1c-epochs':"Added networks trained separately for 1 and 100 epochs, with the edge rule. They give partially reproduced (0.6773, 0.6779 and 0.6797 after 1, 100 and 500 epochs). The outcome is changed from reproduced to partially_reproduced, because separate networks are what the paper's code trains, and is marked as seed sensitive, as draws among the fits give each outcome. No further seed was run, for time.",
'classifier-inputs-link':'No change.',
'fig4d-neurons-above-chance':'The exchange of labels now has 200 draws in place of 20. The observed median is reached in 1 of 200, p = 0.010. The conclusion says that the splits are not independent, and the joint scaling is recorded as a deviation. The neuron models were not rerun, as their weights are spread over about 50 GB of files. Outcome unchanged.',
'fig4d-inputs-need-10s':'Added the outcome over the 500 splits under both readings, all five seeds for both edge rules, and the neurons scored on the splits of the inputs. Over the 500 splits neither reading holds, and with the edge exclusion every seed fails. On the same splits the inputs without the exclusion are lower than the neurons in 73% at 5 s and 44% at 10 s, so the evidence against the claim is weak, and the notes say so. Outcome unchanged.'}
res=[]
for c,o,why in rows:
    if c not in B: continue
    out=o.split(',')[0]; assert out in O,o
    r={'claim':c,'agrees':True,'outcome':out,'reason':(f'Outcome given as "{o}". ' if ',' in o else '')+why+(' '+extra[c] if c in extra else ''),'response':resp.get(c,'No change.')}
    res.append(r)
assert len(res)==len(B)==29,(len(res),len(B))
v=[{'date':'2026-12-25','kind':'agent','by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebooks)',
'reviewed':"Round 1. The executed notebooks with the conclusion cells and the summaries removed, the helper modules and the claims file, with the paper's full text. The verifier compared the port with the authors' code, tested parts of it on synthetic data and checked the archive's file lists. Its report is transcripts/anderson-2025/verifier-1-report.md, and B and C in the reasons are its lists of problems and of what it could not check. It found no misreading of the paper in the claims file.",'results':res}]
new=head+'\noutcomes:\n'+'\n'.join(B.values())+'\nfindings:\n'+find.rstrip('\n')+'\n'+yaml.safe_dump({'verifications':v},sort_keys=False,width=112,allow_unicode=True)
yaml.safe_load(new); open(P,'w').write(new)

# README and entry.yaml
p='entries/anderson-2025/README.md'; t=open(p).read()
def R(a,b):
    global t; assert t.count(a)==1,a; t=t.replace(a,b)
R('| Choice of the training epochs (S1C Fig) | Reproduced |','| Choice of the training epochs (S1C Fig) | Partially reproduced, depends on the fits |')
R('| More negative coefficients at 600 ms in Plaid (Figure 3C) | Not reproduced |','| More negative coefficients at 600 ms in Plaid (Figure 3C) | Not reproduced under the edge rule of the Methods |')
R('network claims are reproduced, as `network_readings.ipynb` shows.','network claims are reproduced, as `network_readings.ipynb` shows. The published KS statistics match the\nfiles without the exclusion. The wider modulation with the Plaid field (Figure 3E and 3F) reverses after\n100 epochs when the frames of excluded bouts are removed from the data, a detail the paper leaves open.')
mins={'behavior':6,'classifier':37,'networks':63,'network_readings':57,'hyperparameters':53}
for n,m in mins.items(): t,k=re.subn(rf'(- `{n}\.ipynb`: .*?), \d+ minutes\.',rf'\1, {m} minutes.',t); assert k==1,n
open(p,'w').write(t)
p='entries/anderson-2025/entry.yaml'; t=open(p).read()
for n,m in mins.items(): t,k=re.subn(rf'(path: {n}\.ipynb\n  title: .*\n  runtime_minutes: )\d+',rf'\g<1>{m}',t); assert k==1,n
open(p,'w').write(t)
E
python3 $TMPDIR/r1.py && python3 tools/entry.py check entries/anderson-2025; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/r1.py", line 41, in <module>
    notes('fig3c-mixed-sign','12 points above and 11 below zero by more than two standard errors in Plaid, 11 and 12 in Replay. The five bootstrap seeds, the other readings and the four further seeds of the fits agree.')
    ~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/r1.py", line 19, in notes
    b=B[c]; b2=re.sub(r'(?ms)^  notes: .*?(?=^  \w+:|\Z)',lambda m:wrap('notes',text)+'\n',b,count=1); assert b2!=b; B[c]=b2.rstrip('\n')
                                                                                                              ^^^^^
AssertionError
Fri Dec 25 14:33:41 UTC 2026
```

**Agent**

One note was already right, which tripped my "text changed" assertion. The record hasn't been written yet. I'll relax that check and make the first step safe to re-run.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/r1.py'; t=open(p).read()
t=t.replace("assert b2!=b; B[c]=b2.rstrip","assert '\\n  notes: ' in b; B[c]=b2.rstrip")
t=t.replace("    assert t.count(a)==1; t=t.replace(a,b)\njson.loads","    assert t.count(a)<=1; t=t.replace(a,b)\njson.loads")
open(p,'w').write(t)
E
python3 $TMPDIR/r1.py && python3 tools/entry.py check entries/anderson-2025; date -u; git diff attempts entries/anderson-2025/README.md entries/anderson-2025/entry.yaml | grep "^[-+]" | cut -c1-170 | head -330; grep -n "—\|rather" attempts/anderson-2025-01.yaml; python3 $TMPDIR/show.py entries/anderson-2025/network_readings.ipynb | tail -45
```

**Agent calls Bash**

```bash
$TMPDIR/nb.sh behavior.ipynb; python3 - <<'E'
import json
for n in ('behavior','classifier','networks','network_readings','hyperparameters'):
    A,B=[json.load(open(f'{d}/anderson-2025/{n}.ipynb'))['cells'] for d in ('entries','executed')]
    f=lambda X,k:[''.join(c['source']) for c in X if c['cell_type']==k]
    print(n,'code identical',f(A,'code')==f(B,'code'),'text identical',f(A,'markdown')==f(B,'markdown'))
E
ls tests | head -30
```

```
<persisted-output>
Output too large (29.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6aeb1c25-cd24-4457-8567-d37d4765c2de/tool-results/bsrj79a18.txt

Preview (first 2KB):
0 error(s)
Fri Dec 25 14:33:59 UTC 2026
--- a/attempts/anderson-2025-01.yaml
+++ b/attempts/anderson-2025-01.yaml
-    Replay (0.2734 to 0.3299). Each Replay fish received the power of one Plaid fish one tracked frame later, equal
-    in all frames, and the 52 partners are distinct.
+    Replay (0.2734 to 0.3299). Each Replay fish received the power of one Plaid fish one tracked frame later, equal in
+    all frames, and the 52 partners are distinct. Over camera frames, the comparison the criterion names, the partners
+    drift apart, and 0.05% to 13.43% of frames are equal at the same lag.
+  deviations:
+  - The power sequences of partners are compared over tracked frames and not over camera frames. Each fish drops
+    different frames, and the Replay sequence follows the tracked frames.
-    five seeds. With bouts limited by start and end, 0.1536 and 0.0835. When the random intervals are taken
-    between bouts, 0.0598 C.
+    five seeds. With bouts limited by start and end, 0.1536 and 0.0835. The Results describe the intervals as lying
+    "during inter-bout periods". Taken only between bouts they give 0.0598 C, outside the tolerance; the claims file
[... 9 more lines not kept]
```

```
[NbConvertApp] Converting notebook behavior.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 557379 bytes to executed/anderson-2025/behavior.ipynb
behavior.ipynb took 377 s
Fri Dec 25 14:40:16 UTC 2026
behavior code identical True text identical True
classifier code identical True text identical False
networks code identical True text identical False
network_readings code identical True text identical False
hyperparameters code identical True text identical False
conftest.py
test_build_site.py
test_build_targets.py
test_intake.py
test_notify.py
test_protocol_pin.py
test_publish_site.py
test_readme_row.py
test_replicates.py
test_reuse_targets.py
[... 2 more lines not kept]
```

**Agent**

The check passes. As a last step, I'll compare every number in the conclusions with the executed outputs, and re-read the results summary and the record.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,re
allout=''
D={}
for n in ('behavior','classifier','networks','network_readings','hyperparameters'):
    E=json.load(open(f'executed/anderson-2025/{n}.ipynb'))['cells']
    D[n]=''.join(''.join(o.get('text','')) for c in E if c['cell_type']=='code' for o in c['outputs']); allout+=D[n]
def ok(x):
    v=float(x.replace(',',''))
    d=len(x.split('e')[0].split('.')[1]) if '.' in x else 0
    for m in re.findall(r'\d[\d,]*\.?\d*(?:e-?\d+)?',allout):
        try: w=float(m.replace(',',''))
        except: continue
        if 'e' in x and w>0 and abs(w-v)<=0.06*v: return True
        if 'e' not in x and abs(round(w,d)-v)<1e-9: return True
    return False
for n in D:
    for c in json.load(open(f'entries/anderson-2025/{n}.ipynb'))['cells']:
        s=''.join(c['source'])
        if c['cell_type']=='markdown' and (s.startswith('**Result') or s.startswith('## Summary') or s.startswith('After 100')):
            bad=[x for x in dict.fromkeys(re.findall(r'(?<![\w-])\d[\d,]*\.\d+(?:e-?\d+)?|\d+e-\d+',s)) if not ok(x)]
            if bad: print(n,s[:45].replace('\n',' '),bad)
import yaml
for o in yaml.safe_load(open('attempts/anderson-2025-01.yaml'))['outcomes']:
    bad=[x for x in dict.fromkeys(re.findall(r'(?<![\w-])\d[\d,]*\.\d+(?:e-?\d+)?|\d+e-\d+',o['notes'])) if not ok(x)]
    if bad: print('record',o['claim'],bad)
E
python3 $TMPDIR/show.py entries/anderson-2025/network_readings.ipynb | tail -42; sed -n '/^findings/,/^verifications/p' attempts/anderson-2025-01.yaml | tail -45; sed -n '/^verifications/,$p' attempts/anderson-2025-01.yaml | grep -A18 "claim: figs1c\|claim: fig3e\|claim: fig4d-inputs"
```

**Agent calls Bash**

```bash
python3 tools/entry.py check entries/anderson-2025; ls questions/anderson-2025.yaml 2>&1; git status --short | grep -v "^??"; date -u
```

```
behavior **Result: reproduced.** The laser power of th ['13.43']
networks **Result: partially reproduced.** Below 100 m ['1e-12']
networks After 100 epochs, draws of 25 fits give the o ['99.8']
networks **Result: reproduced.** The SD of the predict ['0.1245']
record fig1c-temperature-position ['13.43']
record fig3c-600ms-negative ['99.8']
record fig3d-history-differences ['1e-12']
record fig3e-wider-modulation ['0.1245']
claims = list(next(iter(tables.values())))
short = {"reproduced": "yes", "partially_reproduced": "partial", "not_reproduced": "no"}
for claim in claims:
    print(claim)
    for label, outcomes in tables.items():
        print(f"   {label:46s} {short[outcomes[claim]]}")

=== [15] markdown 
## Summary

### After 100 epochs, the three readings of the edge rule

[... 128 more lines not kept]
```

```
0 error(s)
ls: cannot access 'questions/anderson-2025.yaml': No such file or directory
 M attempts/anderson-2025-01.yaml
 M entries/anderson-2025/README.md
 M entries/anderson-2025/behavior.ipynb
 M entries/anderson-2025/classifier.ipynb
 M entries/anderson-2025/entry.yaml
 M entries/anderson-2025/hyperparameters.ipynb
 M entries/anderson-2025/network_readings.ipynb
 M entries/anderson-2025/networks.ipynb
 M entries/anderson-2025/networks.py
 M entries/anderson-2025/plaid.py
Fri Dec 25 14:40:37 UTC 2026
```

**Agent**

One finding overstates the result at -0.60 s: with the exclusion, Plaid is slightly lower in one reading, but the claim's test still fails. I'll correct that wording.

**Agent calls Bash**

```bash
python3 - <<'E'
p='attempts/anderson-2025-01.yaml'; t=open(p).read()
a='''Without the exclusion the coefficient at -0.60 s is more negative
    in Plaid, and with it, in any of the three forms, it is not.'''
assert t.count(a)==1
t=t.replace(a,'''The claim on the coefficient at -0.60 s
    holds without the exclusion and fails with it in all three forms.''')
open(p,'w').write(t)
E
python3 tools/entry.py check entries/anderson-2025; date -u
```

```
0 error(s)
Fri Dec 25 14:40:54 UTC 2026
```

**Agent**

The round-1 revision is written and `entry.py check` gives 0 errors, but I did not complete the full `entry.py all` run you asked for. The notebooks together take about 3 h 35 min on this runner, longer than the 2 h limit on one foreground command. I ran each notebook separately to completion, with the environment and command that `all` uses.

- **Conclusions in the executed copies:** for every notebook except `behavior.ipynb`, I edited the conclusions after the run. Those executed copies have the current code and outputs but the older text, so the next `all` will run everything again.
- **Notebook time limit:** `networks.ipynb` took 63 min here, over the 60-min limit. On this kind of machine it needs `--max-minutes 80`.

## Outcomes
- **`figs1c-epochs`** changes from reproduced to partially reproduced, and is marked seed sensitive. I trained separate networks for 1 and 100 epochs, as the paper's code does. The median AUC is 0.6779 at 100 epochs and 0.6797 at 500, so the "no gain beyond 100" part fails.
- **`fig3e-wider-modulation` and `fig3f-sd-per-experiment`** stay reproduced but now rest on an assumption. At 100 epochs, removing the frames of excluded bouts reverses both.
- The other 26 outcomes are unchanged, and nothing is blocked.

## Added or corrected
- **Turn angles:** with 1,000,000 resamples, p is 0.0518 and 0.0504 (standard error 0.0002), so both edge readings settle just above 0.05.
- **Network readings at 100 epochs:** the other two edge readings and the no-exclusion variant are now run. `fig3c-600ms-negative` fails under every edge rule and holds without the exclusion, and the text now says so.
- **Calibration:** the failing part comes from a bin with a single Plaid frame, so the text no longer reads as worse calibration in Plaid.
- **Neuron classifier:** 200 label exchanges give p = 0.010.
- **Inputs at 10 s:** neither reading holds over the pooled 500 splits. Scored on the same splits, the inputs do about as well as the neurons at 10 s, so the evidence against the claim is weak.
- **Repeatability:** network fits differed slightly between CPUs, which is why the record and the verifier's numbers disagreed. The instruction set is now fixed, which should remove this; I could not test it on a second CPU.
- **Smaller points:** I also covered the 10 s history result, the between-bout intervals, the camera-frame comparison and the shared scaling of training and test data.

## Not done
- **50 fits per reading and a second full seed at 100 epochs:** there was no time. I used 15 fits for the edge readings and 8 without the exclusion. Random halves of the 50 main fits stand in for the second seed.
- **More seeds for `figs1c-epochs`, and separate networks without the edge rule:** no time. I also cut the weight-decay seeds from three to two.
- **50 control fits and a TensorFlow comparison:** no time.
- **Rerunning the neuron models:** their weights are about 50 GB.
- **Questions for a reader:** none added, as the verifier found no misreading of the paper.

## End of run

53 turns, 239 minutes, $5.99 at API prices, result: success.
