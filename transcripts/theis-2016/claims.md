# theis-2016 · claims · run 49120823521

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper claims tools
```

```
<persisted-output>
Output too large (57.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/eaa5aece-2b03-4f27-b3d2-e75e78974788/tool-results/bhrs4hwv0.txt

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

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper claims tools
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
[... 500 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,198p docs/protocol.md
```

```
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
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
  only when it believes the file misreads the paper.
[... 177 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml | head -150; cat paper/cai-3.data-description.txt | head -80; wc -l paper/*.txt; cat papers/datasets/theis-2016.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuron.2016.04.014.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 80,182p paper/cai-3.data-description.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuron.2016.04.014.txt",
 "offset": 606
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Paper text is complete (PMC author manuscript plus the publisher's supplement). Now reading the linked code, lucastheis/c2s.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/lucastheis/c2s && cd c2s && git log -1 --format='%H %cd' && ls -R | head -50
```

```
9f12398a33a17e557b4a689f1dce902123c6f2eb Fri Dec 23 11:17:15 2016 +0000
.:
LICENSE
README.md
c2s
doc
scripts
setup.py

./c2s:
__init__.py
c2s.py
experiment.py
roc.pyx
utils.py

./doc:
api
epydoc.config
epydoc.css
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/c2s && wc -l c2s/c2s.py scripts/*.py && cat scripts/c2s-leave-one-out.py scripts/c2s-evaluate.py
```

```
1002 c2s/c2s.py
   243 scripts/c2s-evaluate.py
    57 scripts/c2s-info.py
   119 scripts/c2s-leave-one-out.py
    74 scripts/c2s-predict.py
    61 scripts/c2s-preprocess.py
   120 scripts/c2s-train.py
    96 scripts/c2s-visualize.py
  1772 total
#!/usr/bin/env python

"""
Measure the performance of STM based spike prediction by repeatedly
using all but one cell for training and the remaining cell for testing.
"""

import os
import sys

from argparse import ArgumentParser
[... 352 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/c2s && grep -n "^def \|downsampl\|corrcoef\|fps\|percentile\|resample\|filter\|def evaluate" c2s/c2s.py | head -100; cat README.md | head -80
```

```
7:the entries C{calcium} and C{fps}, which correspond to the recorded fluorescence trace and
11:	>>>	{'calcium': [[0., 0., 0., 0.]],     'fps': 10.4},
12:	>>>	{'calcium': [[0., 0., 0., 0., 0.]], 'fps': 12.1}]
33:	>>>	{'calcium': [[0., 0., 0., 0.]],     'spikes': [[0, 1, 0, 2]],    'fps': 10.4},
34:	>>>	{'calcium': [[0., 0., 0., 0., 0.]], 'spikes': [[0, 0, 3, 1, 0]], 'fps': 12.1}]
39:	>>>	{'calcium': [[0., 0., 0., 0.]],     'spike_times': [[15.1, 35.2, 38.1]],      'fps': 10.4},
40:	>>>	{'calcium': [[0., 0., 0., 0., 0.]], 'spike_times': [[24.2, 28.4 32.7, 40.2]], 'fps': 12.1}]
58:@undocumented: percentile_filter
59:@undocumented: downsample
78:from numpy import percentile, asarray, arange, zeros, where, repeat, sort, cov, mean, std, ceil
80:from numpy import corrcoef, array, eye, dot, empty, seterr, isnan, any, zeros_like
82:from scipy.signal import resample
106:def load_data(filepath):
133:				if 'fps' in entry:
134:					entry['fps'] = float(entry['fps'])
166:def preprocess(data, fps=100., filter=None, verbosity=0, fps_threshold=.1):
172:		2. Normalize the range of the calcium trace by the 5th and 80th percentile.
175:	If C{filter} is set, the first step is replaced by estimating and removing a baseline using
176:	a percentile filter (40 seconds seems like a good value for the percentile filter).
181:	@type  fps: float
[... 122 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/c2s && sed -n 166,272p c2s/c2s.py; sed -n 557,780p c2s/c2s.py; sed -n 865,885p c2s/c2s.py
```

```
def preprocess(data, fps=100., filter=None, verbosity=0, fps_threshold=.1):
	"""
	Normalize calcium traces and spike trains.

	This function does three things:
		1. Remove any linear trends using robust linear regression.
		2. Normalize the range of the calcium trace by the 5th and 80th percentile.
		3. Change the sampling rate of the calcium trace and spike train.

	If C{filter} is set, the first step is replaced by estimating and removing a baseline using
	a percentile filter (40 seconds seems like a good value for the percentile filter).

	@type  data: list
	@param data: list of dictionaries containing calcium/fluorescence traces

	@type  fps: float
	@param fps: desired sampling rate of signals

	@type  filter: float/none
	@param filter: percentile filter length in seconds
[... 331 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "with_inputs\|with_labels" docs/protocol.md | head; sed -n '/^### 4. Lock/,/^### 5/p' docs/protocol.md | head -5; grep -n "^### 1\.\|1\.6\|methods_underspecified" docs/protocol.md | head
```

````
149:     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
246:     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
247:     `with_inputs` and `elsewhere` claims are counted apart, each group on
249:   - `with_labels` is for outside sources that only name or map codes the
288:   - The notes of a `with_inputs` claim say which side a difference comes
### 4. Lock, check and run

```bash
python tools/entry.py lock entries/<name>
python tools/entry.py all  entries/<name>    # check, then run from a clean environment
45:### 1. Get the paper
134:     the claim as `methods_underspecified` when no choice is defensible
135:     (author, step 1.6), with every result shown. An outcome that rests on a
190:not say what the paper says (author, step 1.6, and "Hand over for
215:### 1. Establish what can be tested
302:   - `methods_underspecified`: neither the paper nor its code fixes the
339:     would be arbitrary, is the claim blocked as `methods_underspecified`,
426:  passage of the paper it was taken from (author, step 1.6), an assumption
528:    `methods_underspecified` even though the analysis ran.
536:  1.6).
````

**Agent calls Bash**

```bash
sed -n 230,300p docs/protocol.md
```

```
unless an earlier one matches the claims file's description better. Say
   why in the notebook's header. If versions differ in content the analysis
   uses, show the difference. When the version you pin is not the newest
   published one, look for each problem you find in the data in the newest
   version too, and record which versions have it (step 5, `findings`): a
   problem that a later version fixed matters for the paper, and no longer
   for someone who takes the dataset today.
4. Decide what comes from outside the dataset. Data from elsewhere may be
   used only when the claims file says the paper relies on it, it is public,
   and it is pinned: a DOI, or a repository at a commit. Record each under
   `inputs` in the attempt. A claim whose outside input is not public is
   blocked with `data_missing`, and its notes say where you looked.

   The registry judges the dataset, so claims that use outside data are
   kept apart:
   - Each claim says what its test uses: `data: dataset` (the default),
     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
     `with_inputs` and `elsewhere` claims are counted apart, each group on
     its own; the others count towards what is said about the dataset.
   - `with_labels` is for outside sources that only name or map codes the
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
grep -l "simulat" claims/*.yaml | head; grep -n -B2 -A8 "data: elsewhere" claims/*.yaml | head -40; head -60 claims/dana-2016.yaml
```

```
claims/alonso-2020.yaml
claims/andrews-2024.yaml
claims/athalye-2023.yaml
claims/belal-2026.yaml
claims/bezaire-2016.yaml
claims/bianchi-2022.yaml
claims/bouchard-2013.yaml
claims/brudner-2026.yaml
claims/bruno-2017.yaml
claims/buccino-2020.yaml
claims/adams-2017.yaml-289-    not taking Levodopa, and with at least 500 keystrokes) was used to validate the accuracy of
claims/adams-2017.yaml-290-    the ML predictions
claims/adams-2017.yaml:291:  data: elsewhere
claims/adams-2017.yaml-292-  where: PhysioNet nqmitcsxpd (neuroQWERTY MIT-CSXPD)
claims/adams-2017.yaml-293-  expected:
claims/adams-2017.yaml-294-  - quantity: Group B participants
claims/adams-2017.yaml-295-    value: 50
claims/adams-2017.yaml-296-    tolerance: 5
claims/adams-2017.yaml-297-  - quantity: Group B PD participants
claims/adams-2017.yaml-298-    value: 12
[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python -c "
import fitz
d=fitz.open('paper/10.1016-j.neuron.2016.04.014.supp-mmc1.pdf')
print(len(d))
for i in [1,5,6]:
    d[i].get_pixmap(dpi=80).save(f'p{i}.png')
"; ls $TMPDIR/*.png
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuron.2016.04.014.supp-mmc1.pdf",
 "pages": "1-6"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

PDF pages can't be rendered here (no poppler), so the algorithm subsets in Figs. 6, 7 and S5 stay open. Checking the checker's schema, then writing the file.

**Agent calls Bash**

```bash
sed -n 1,80p tools/claims_check.py; grep -n "KEYS\|allowed\|'kind'\|data_values\|DATA" tools/claims_check.py | head -30
```

```
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
"""

from __future__ import annotations

import html
import re
import sys
import unicodedata
from pathlib import Path

[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/claims.schema.json'));
import pprint
c=s['properties']['claims']['items']
print(json.dumps(c,indent=0)[:4000])
print(s['required'], list(s['properties']))"
```

```
{
"type": "object",
"additionalProperties": false,
"required": [
"id",
"statement",
"source"
],
"properties": {
"id": {
"description": "Stable within the file, e.g. fig2b.",
"type": "string",
"pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"
},
"statement": {
"description": "The finding in one or two sentences, in words. Not a copy of the figure.",
"type": "string",
"minLength": 1
},
"source": {
[... 126 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/claims.schema.json'));
print(json.dumps(s['\$defs'],indent=0)[:3500]); print(json.dumps(s['properties']['dataset']))"
```

```
{
"expected": {
"type": "object",
"additionalProperties": false,
"required": [
"quantity",
"value"
],
"properties": {
"quantity": {
"type": "string"
},
"value": {
"type": "number"
},
"tolerance": {
"type": "number",
"minimum": 0
},
"unit": {
[... 83 more lines not kept]
```

**Agent**

Now writing the claims file.

**Agent calls Write**

```json
{
 "file_path": "claims/theis-2016.yaml",
 "content": "# Claims for Theis, Berens, Froudarakis, Reimer, Roman Roson, Baden, Euler, Tolias & Bethge (2016),\n# Neuron 90(3), 471-482, \"Benchmarking Spike Rate Inference in Population Calcium Imaging\",\n# doi:10.1016/j.neuron.2016.04.014, on CRCNS data set cai-3 (doi:10.6080/K05D8PS8).\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-13,\n# protocol as stated in docs/protocol.md (Reader), version pilot-20.\n#\n# Text read: the accepted author manuscript in PubMed Central (PMC4888799, JATS XML flattened to\n# text under paper/), with Summary, Introduction, Results, Discussion, Methods, the legends of\n# Figures 1 to 8 and Tables 1 and 2; and the publisher's Supplemental Information (mmc1.pdf, read\n# from its text): the legends of Figures S1 to S6 and the Supplementary Experimental Procedures.\n# The PDF of the main paper was not supplied, so the bar heights and the significance markers of\n# Figures 2 to 8 could not be read; no claim rests on a value read from a figure. The supplement\n# PDF could not be rendered here, so the algorithm subsets named only in the legends of Figures\n# 6, 7 and S5 (\"see legend for color code\") are not known (open detail 4 below).\n# Figure numbering in the manuscript text is off by one for the artificial data: the Results\n# cite \"Fig. 7\" for them, the Discussion and the legends make them Figure 8; the claims use\n# Figure 8.\n#\n# Code: the paper links https://github.com/lucastheis/c2s (read at commit 9f12398a33a1, 2016-12-23).\n# It holds the STM method: c2s/c2s.py with preprocess (robust linear detrending with a three-scale\n# Gaussian scale mixture, normalisation to the 5th and 80th percentiles, scipy.signal.resample to\n# 100 Hz), train (1000 ms windows, PCA keeping 95% of the variance, STM with 3 components and 2\n# quadratic features, 4 models averaged geometrically), predict, and evaluate (correlation, AUC and\n# information gain after summing non-overlapping groups of 10 ms bins); scripts c2s-leave-one-out.py\n# (holds out all traces sharing a cell_num together, so the segments of one cell are never split\n# between training and test) and c2s-evaluate.py (default bin factors 1, 2, 3, 4, 5, 10, 15, 20,\n# 25, 30, 40, 50 of 10 ms, that is 10 to 500 ms; results per trace, unweighted by default). It\n# holds no code for the other algorithms, the figures, the statistics, the training-set-size\n# analysis or the simulations. The other algorithms come from the paper's footnotes and Methods:\n# VP10 https://github.com/jovo/fast-oopsi, VP09 https://github.com/jovo/smc-oopsi, OD13\n# http://www.commsp.ee.ic.ac.uk/%7Epld/software//ca_transient.zip; PP13 and YF06 were Matlab code\n# \"provided by the authors\", and SI08 was re-implemented by the paper's authors; none of these\n# three is published by the paper.\n#\n# Data the paper used (Table 1; Results, Benchmarking spike inference algorithms; Methods and\n# Supplementary Experimental Procedures). Simultaneous two-photon calcium imaging and loose-patch\n# (juxtacellular) spike recordings, spikes extracted by thresholding, all resampled to 100 Hz.\n# Dataset 1, V1 layer 2/3 of anesthetized mice, OGB-1, 3D AOD scanning at 322.5 +- 53.2 Hz, 16\n# neurons, 19,876 spikes. Dataset 2, anesthetized V1, OGB-1, 2D galvo at 11.8 +- 0.9 Hz, 31\n# neurons, 32,385 spikes. Dataset 3, anesthetized V1, GCaMP6s, resonant scanning at 59.1 Hz, 19\n# segments from 11 neurons (2 mice), 23,974 spikes, spontaneous activity. Dataset 4, ex vivo\n# retina, retinal ganglion cells, OGB-1, galvo at 7.8 Hz, 9 cells, 12,488 spikes, light stimuli.\n# Dataset 5, awake head-fixed V1 on a treadmill (Styrofoam ball), GCaMP6s, 59.1 Hz, 15 segments\n# from 6 neurons (1 mouse), 12,413 spikes, with ball velocity used to split moving from stationary\n# periods (threshold 0.5 cm/s, 5 s before and after). In all, 90 traces from 73 neurons. The V1\n# OGB-1 mice saw no stimulus, gratings, or natural and phase-scrambled movies. Outside data: the\n# GENIE data of the Svoboda lab on crcns.org (GCaMP5 9 cells, GCaMP6f 11, GCaMP6s 9), cited as\n# Svoboda (2014) with no identifier; by its description it is CRCNS cai-1. Simulated data come\n# from a generative model (Methods, Generation of artificial data).\n# The data set cai-3, by its description (paper/cai-3.data-description.txt, read for that alone),\n# holds datasets 1 to 5 as calcium traces and spike trains at 100 Hz, with spike times and, for\n# datasets 3 and 5, the cell of each segment; it says it is a subset of the paper's data (the\n# training set of a later competition), with the rest withheld. The description lists no ball\n# velocity. Which claims the deposited subset can test is the author's to find.\n#\n# Method common to the claims, from the Methods and the code, unless a claim says otherwise.\n# Preprocessing (Methods, Preprocessing; c2s preprocess): resample to 100 Hz, remove a linear\n# trend by robust regression with K = 3 Gaussian scale mixture residuals, scale so the 5th\n# percentile is 0 and the 80th is 1. STM (Methods, Supervised learning; c2s train and\n# c2s-leave-one-out.py defaults): 1000 ms windows centred on each bin, PCA keeping at least 95% of\n# the variance, K = 3, M = 2, L-BFGS on the Poisson log-likelihood, 4 random initialisations with\n# predictions averaged geometrically. Cross-validation (Methods, Performance evaluation): leave one\n# cell out within a dataset, all segments of the held-out cell tested together (code). Evaluation\n# (Methods, Performance evaluation; c2s evaluate): bins of 40 ms (4 bins of 10 ms summed, non\n# overlapping) unless stated; correlation is Pearson's r per trace between binned true and\n# inferred spike trains; information gain per trace in bits after a monotonic piecewise linear\n# function f (10 support points at percentiles of the predictions, smoothness penalty 5e-8, SLSQP)\n# fitted to maximise information gain over all cells of the evaluated set, with the baseline rate\n# the average firing rate over all traces of that set (code); relative information gain is the sum\n# over cells of information gain over the sum of marginal entropies; AUC per trace counts a bin with\n# n spikes n times (code). Since the marginal entropy of a trace does not depend on the algorithm,\n# algorithms rank the same per trace in information gain and in relative information gain.\n# Statistics (Methods, Statistical analysis): mean +- 2 SEM by generalized Loftus and Masson\n# standard errors for repeated measures; a one-sided Wilcoxon signed rank test of the STM against\n# its next best competitor per dataset, or of the best model against the STM when the STM is not\n# best, * p < 0.05, ** p < 0.01.\n#\n# Details the paper and its code leave open, named again in the claims they touch:\n# (1) the hyperparameter grids of the competitors (54 VP10 sets over observation noise and\n#     expected spike count, 66 YF06 sets over low-pass cutoff, deconvolution time constant and\n#     iterative smoothing; the OD13 time constant range; the SI08 regularisation range) are not\n#     listed, and PP13, YF06 and SI08 have no implementation published with the paper; readings\n#     (a) public implementations of the same methods (for PP13 the published successor of\n#     Pnevmatikakis et al. 2016), with grids spanning the parameters named; (b) the STM alone\n#     against the competitors that can be run as the paper ran them (VP10, VP09, OD13);\n# (2) \"next best competitor\" for the Wilcoxon test is read as the competitor with the highest mean\n#     over traces of the dataset;\n# (3) how a value \"across all recordings\" pools the four datasets (traces pooled, N = 75);\n# (4) the algorithm subsets of Figures 6, 7 and S5, given only in figure legends not readable here;\n#     readings (a) all seven algorithms of Table 2; (b) those of Figure 2 that were not shown to\n#     fail on the anesthetized data, at least SI08, PP13, VP10 and YF06;\n# (5) Table 1's sp/s, read as (a) total spikes over total recording time, or (b) the mean over\n#     traces of each trace's rate.\nschema_version: 2\npaper: doi:10.1016/j.neuron.2016.04.014\nclaims:\n- id: table1-datasets\n  statement: The benchmark comprises 90 traces from 73 neurons with more than 100,000 spikes, in\n    four main datasets (V1 OGB-1 AOD, 16 neurons; V1 OGB-1 galvo, 31 neurons; V1 GCaMP6s, 19\n    segments from 11 neurons; retina OGB-1, 9 cells) and an awake V1 GCaMP6s dataset of 15\n    segments from 6 neurons, with the spike counts and mean rates of Table 1.\n  source: Results, Benchmarking spike inference algorithms on experimental data, paragraph 1;\n    Table 1\n  quote: we acquired a large benchmark dataset with a total of 90 traces from 73 neurons, in which\n    we simultaneously recorded calcium signals and spikes ( Fig. 1b ; in total >100,000 spikes)\n  expected:\n  - quantity: traces, all datasets\n    value: 90\n    tolerance: 9\n  - quantity: neurons, all datasets\n    value: 73\n    tolerance: 7.3\n  - quantity: dataset 1 neurons\n    value: 16\n    tolerance: 1.6\n  - quantity: dataset 1 spikes\n    value: 19876\n    tolerance: 1987.6\n  - quantity: dataset 1 rate\n    value: 1.86\n    tolerance: 0.186\n    unit: spikes/s\n  - quantity: dataset 2 neurons\n    value: 31\n    tolerance: 3.1\n  - quantity: dataset 2 spikes\n    value: 32385\n    tolerance: 3238.5\n  - quantity: dataset 2 rate\n    value: 2.47\n    tolerance: 0.247\n    unit: spikes/s\n  - quantity: dataset 3 segments\n    value: 19\n    tolerance: 1.9\n  - quantity: dataset 3 neurons\n    value: 11\n    tolerance: 1.1\n  - quantity: dataset 3 spikes\n    value: 23974\n    tolerance: 2397.4\n  - quantity: dataset 3 rate\n    value: 2.58\n    tolerance: 0.258\n    unit: spikes/s\n  - quantity: dataset 4 cells\n    value: 9\n    tolerance: 0.9\n  - quantity: dataset 4 spikes\n    value: 12488\n    tolerance: 1248.8\n  - quantity: dataset 4 rate\n    value: 4.36\n    tolerance: 0.436\n    unit: spikes/s\n  - quantity: dataset 5 segments\n    value: 15\n    tolerance: 1.5\n  - quantity: dataset 5 neurons\n    value: 6\n    tolerance: 0.6\n  - quantity: dataset 5 spikes\n    value: 12413\n    tolerance: 1241.3\n  - quantity: dataset 5 rate\n    value: 4.87\n    tolerance: 0.487\n    unit: spikes/s\n  criterion: Counts are taken per dataset from the traces, their cell labels (datasets 3 and 5)\n    and the spike trains. Spikes are counted from the spike times or the binned trains, whichever\n    the data hold, and both are reported if they differ. The rate (open detail 5) is read as (a)\n    total spikes over total recording time or (b) the mean of per-trace rates; it matches under\n    either. Reproduced when every value is within tolerance; partially reproduced when the\n    datasets present match in their rates but not all counts. The paper's own totals are not\n    fully consistent (the awake claim says the anesthetized and ex vivo data hold 75 traces from\n    70 cells, where Table 1 gives 16 + 31 + 11 + 9 = 67 cells); this is noted, not judged.\n- id: fig2a-stm-best-correlation\n  statement: On each of the four anesthetized or ex vivo datasets, the STM reconstructs the true\n    spike train with a higher correlation (40 ms bins, leave-one-cell-out) than every other\n    algorithm.\n  source: Results, Supervised learning sets benchmark, paragraph 2; Figure 2a\n  quote: A quantitative comparison revealed that our STM method reconstructed the true spike trains\n    better than its competitors, yielding a consistently higher correlation and information gain\n    for all four datasets ( Fig. 2a, b ; evaluated at 25 Hz; for statistics, see figure)\n  criterion: Common method of the header, datasets 1 to 4 (n = 16, 31, 19 and 9 traces in the\n    paper), the seven algorithms of Table 2 plus the raw calcium trace as baseline. For each\n    dataset the mean correlation over traces. Reproduced when the STM has the highest mean on all\n    four datasets; partially reproduced on two or three. The one-sided Wilcoxon signed rank test\n    of the STM against the next best competitor (open detail 2) is reported per dataset; the\n    paper's markers are in the figure only, not in the text read. The competitors are run under\n    the readings of open detail 1; under reading (b) the claim is judged against VP10, VP09 and\n    OD13 and the outcome says it is partial in scope.\n- id: fig2b-stm-best-information-gain\n  statement: On each of the four anesthetized or ex vivo datasets, the STM gains more information\n    about the true spike train than every other algorithm.\n  source: Results, Supervised learning sets benchmark, paragraph 2; Figure 2b\n  quote: A quantitative comparison revealed that our STM method reconstructed the true spike trains\n    better than its competitors, yielding a consistently higher correlation and information gain\n    for all four datasets\n  criterion: As fig2a-stm-best-correlation, with information gain per trace (header; f fitted per\n    algorithm over all traces of the dataset) in place of correlation. Reproduced when the STM has\n    the highest mean information gain on all four datasets; partially reproduced on two or three.\n- id: stm-correlation-improvement\n  statement: Across all 75 recordings, the median improvement in correlation of the STM is 0.12\n    (95% CI 0.07 to 0.14) over SI08 and 0.1 (0.08 to 0.13) over PP13, a median improvement of 33%\n    and 32%.\n  source: Results, Supervised learning sets benchmark, paragraph 2\n  quote: The median improvement in correlation across all recordings achieved by the STM over its\n    two closest competitors was 0.12 (0.07–0.14; median and bootstrapped 95%-confidence interval,\n    N=75) for SI08 ... and 0.1 (0.08–0.13) for PP13 ... yielding a median improvement of 33% and\n    32%, respectively\n  statistics:\n  - about: median STM minus SI08 correlation\n    ci:\n      level: 0.95\n      low: 0.07\n      high: 0.14\n    n: 75 traces of datasets 1 to 4\n  - about: median STM minus PP13 correlation\n    ci:\n      level: 0.95\n      low: 0.08\n      high: 0.13\n    n: 75 traces of datasets 1 to 4\n  expected:\n  - quantity: median correlation improvement over SI08\n    value: 0.12\n    tolerance: 0.05\n  - quantity: median correlation improvement over PP13\n    value: 0.1\n    tolerance: 0.03\n  - quantity: median relative improvement over SI08\n    value: 33\n    tolerance: 3.3\n    unit: percent\n  - quantity: median relative improvement over PP13\n    value: 32\n    tolerance: 3.2\n    unit: percent\n  criterion: Per trace, the STM correlation minus the competitor's, both at 40 ms from\n    leave-one-cell-out within each dataset, pooled over the 75 traces of datasets 1 to 4 (open\n    detail 3); the median and a percentile bootstrap 95% interval over traces (resampling count\n    not given; 10,000 is a standard choice that cannot change the outcome). The differences match\n    when the median lies inside the paper's interval (0.07 to 0.14; 0.08 to 0.13); the tolerances\n    above are the wider side of each interval. The relative improvement is not defined in the\n    paper; readings (a) the median over traces of (STM minus competitor) over the competitor;\n    (b) the median difference over the median competitor correlation; it matches under either.\n    Depends on the SI08 and PP13 implementations (open detail 1); without them the claim is\n    blocked for those comparisons.\n  depends_on:\n  - fig2a-stm-best-correlation\n- id: stm-information-improvement\n  statement: The STM explains 6.8 (5.0 to 7.7) percent points more of the marginal entropy than\n    SI08, and 9.6 (8.1 to 12.1) more than PP13, measured by relative information gain.\n  source: Results, Supervised learning sets benchmark, paragraph 2\n  quote: Similarly, the STM explained 6.8 (5.0–7.7; SI08 ) and 9.6 (8.1–12.1; PP13) percent points\n    more marginal entropy (measured by the relative information gain)\n  statistics:\n  - about: STM minus SI08 relative information gain\n    ci:\n      level: 0.95\n      low: 5.0\n      high: 7.7\n      unit: percent points\n  - about: STM minus PP13 relative information gain\n    ci:\n      level: 0.95\n      low: 8.1\n      high: 12.1\n      unit: percent points\n  expected:\n  - quantity: relative information gain improvement over SI08\n    value: 6.8\n    tolerance: 1.8\n    unit: percent points\n  - quantity: relative information gain improvement over PP13\n    value: 9.6\n    tolerance: 2.5\n    unit: percent points\n  criterion: Information gain and marginal entropy per trace as in the header. The paper does not\n    say how the difference is summarised; by the preceding sentence (median and bootstrapped 95%\n    interval over N = 75) the readings are (a) the median over the 75 traces of the per-trace\n    difference in information gain over marginal entropy, with a bootstrap interval; (b) the\n    difference in relative information gain (summed information gain over summed entropy) over\n    all 75 traces, bootstrapped over traces; (c) the mean over the four datasets of the\n    per-dataset difference in relative information gain. A value matches when it lies inside the\n    paper's interval (5.0 to 7.7; 8.1 to 12.1); tolerances are the wider side. Depends on the SI08\n    and PP13 implementations (open detail 1).\n  depends_on:\n  - fig2b-stm-best-information-gain\n- id: figs1-auc-similar\n  statement: In AUC the STM performs about the same as SI08 and PP13, with median differences of\n    -0.01 (-0.02 to 0.01) and 0.01 (-0.01 to 0.02).\n  source: Results, Supervised learning sets benchmark, paragraph 3; Figure S1\n  quote: When evaluated with respect to AUC, the performance of the STM model and these two\n    algorithms was about the same ( Suppl. Fig. 1 ), yielding a median difference in AUC of −0.01\n    (−0.02–0.01) and 0.01 (−0.01–0.02)\n  statistics:\n  - about: median STM minus SI08 AUC\n    ci:\n      level: 0.95\n      low: -0.02\n      high: 0.01\n    n: 75 traces of datasets 1 to 4\n  - about: median STM minus PP13 AUC\n    ci:\n      level: 0.95\n      low: -0.01\n      high: 0.02\n    n: 75 traces of datasets 1 to 4\n  expected:\n  - quantity: median AUC difference, STM minus SI08\n    value: -0.01\n    tolerance: 0.02\n  - quantity: median AUC difference, STM minus PP13\n    value: 0.01\n    tolerance: 0.02\n  criterion: AUC per trace at 40 ms as in the code (a bin with n spikes counted n times), STM minus\n    competitor, pooled over the 75 traces; median and bootstrap 95% interval as in\n    stm-correlation-improvement. The sign is read as STM minus competitor, as for the\n    improvements in the same paragraph. Reproduced when both medians lie in the paper's intervals\n    and both bootstrap intervals include 0. Depends on open detail 1.\n- id: figs1-stm-svm-auc\n  statement: An SVM trained on the STM's features (STM+) reaches a higher AUC than SI08 on three of\n    the four datasets.\n  source: Results, Supervised learning sets benchmark, paragraph 3; Figure S1 legend\n  quote: To show that the features extracted by our STM algorithm are more informative about the\n    spike rate than those used by SI08, one can use a SVM on top of these features and obtain on 3\n    out of 4 datasets higher performance than SI08\n  expected:\n    quantity: datasets on which STM+ has a higher mean AUC than SI08\n    value: 3\n    tolerance: 0\n  criterion: The STM+ construction is given only as an SVM on the STM features; which features\n    (the PCA inputs, or the STM's linear and quadratic filter responses) and the SVM settings are\n    open. Readings (a) the STM's filter responses w_k x_t and (u_m x_t)^2 as SVM inputs, with the\n    prediction the distance to the hyperplane, negative values set to zero, as for SI08 (Methods,\n    SI08); (b) the PCA-reduced windows. Mean AUC per dataset; reproduced when STM+ exceeds SI08\n    on exactly 3 datasets under a reading, partially on 2 or 4. Depends on the SI08\n    implementation (open detail 1).\n- id: fig3-correlation-decays-with-bin-width\n  statement: For all algorithms the correlation between inferred and true rates decreases as the\n    bin width becomes finer.\n  source: Results, Supervised learning sets benchmark, paragraph 5; Figure 3\n  quote: Not surprisingly, correlation decayed as a function of bin width for all algorithms\n  criterion: Inference at 100 Hz; evaluation at bin widths of 10, 20, 30, 40, 50, 100, 150, 200,\n    250, 300, 400 and 500 ms (the code's default factors; the Methods give 10 to 500 ms), mean\n    correlation per dataset. Reproduced when, for every algorithm run on every dataset, the mean\n    correlation at 10 ms is below that at 500 ms and the Spearman rank correlation between bin\n    width and mean correlation is positive; partially reproduced when this holds for most\n    algorithm and dataset pairs. Local non-monotonicity is reported, not judged.\n- id: fig3-stm-best-fine-bins\n  statement: The STM outperforms the other algorithms especially at small bin widths; on dataset 1\n    it reaches a mean correlation of 0.4 at bins of about 17 ms, where PP13 needs about 29 ms and\n    SI08 about 58 ms.\n  source: Results, Supervised learning sets benchmark, paragraph 5; Figure 3a; Figure S2\n  quote: However, the STM model performed better than the other algorithms in particular for small\n    bin widths, providing higher temporal resolution ( Fig. 3 ; also Suppl. Fig. 2 ). Consequently,\n    if the desired average correlation between inferred and true spike rates deemed acceptable was\n    0.4, our method was able to achieve that using time bins of ~17 ms, whereas competing methods\n    required ~29 and ~58 ms (PP13 and SI08, respectively; evaluated on dataset 1, Fig. 3a )\n  expected:\n  - quantity: bin width for mean correlation 0.4, STM, dataset 1\n    value: 17\n    tolerance: 1.7\n    unit: ms\n  - quantity: bin width for mean correlation 0.4, PP13, dataset 1\n    value: 29\n    tolerance: 2.9\n    unit: ms\n  - quantity: bin width for mean correlation 0.4, SI08, dataset 1\n    value: 58\n    tolerance: 5.8\n    unit: ms\n  criterion: Mean correlation over dataset 1 traces at the bin widths of\n    fig3-correlation-decays-with-bin-width. The bin width at which it reaches 0.4 is not computed\n    in the paper's text; readings (a) linear interpolation in bin width between the evaluated\n    widths; (b) interpolation in log bin width (Figure 3 axes not readable here). Bins of 17 and\n    29 ms are not whole multiples of 10 ms, so the crossing is necessarily interpolated. The\n    \"in particular for small bin widths\" part is judged on all four datasets; it holds when the\n    STM's lead over the best competitor at 10 ms is larger than at 500 ms on at least three.\n    Reproduced when the three widths match under a reading and the lead part holds. Depends on\n    open detail 1 for PP13 and SI08.\n  depends_on:\n  - fig3-correlation-decays-with-bin-width\n- id: fig3-vp10-fine-bins\n  statement: VP10 (fast-oopsi) performs similarly to the STM at coarse temporal resolution, but its\n    performance falls consistently on all datasets to the level of YF06 as the evaluation sampling\n    rate rises.\n  source: Results, Supervised learning sets benchmark, paragraph 5; Figure 3\n  quote: Interestingly, VP10 (‘fast-oopsi’) performed similar to our method for low sampling rates,\n    but its performance deteriorated consistently on all datasets to the performance level of VF06\n    with increasing sampling rates ( Fig. 3 )\n  criterion: '\"VF06\" is read as YF06, a typo. \"Sampling rate\" is read as the evaluation rate (the\n    inverse bin width), since inference always runs at 100 Hz (same paragraph 4). On each dataset,\n    with mean correlation per bin width: \"similar\" at low rates holds when, at 500 ms, the VP10\n    mean lies within the STM''s 2 SEM interval (the paper''s error bars, Loftus and Masson); \"to\n    the level of YF06\" holds when, at 10 ms, the VP10 mean lies within the YF06 2 SEM interval or\n    is closer to YF06 than to the STM. Reproduced when both hold on all four datasets; partially\n    on two or three. VP10 hyperparameters by cross-validation over a grid not listed (open\n    detail 1); YF06 needs an implementation the paper did not publish.'\n  depends_on:\n  - fig3-correlation-decays-with-bin-width\n- id: fig4-nn-marginal-gain\n  statement: Replacing the STM by a two-hidden-layer neural network improves performance only\n    marginally.\n  source: Results, Supervised learning sets benchmark, paragraph 6; Figure 4; Figure S3\n  quote: To test this, we replaced the STM model by a neural network with two hidden layers, but\n    found that this change resulted in only marginal performance improvement ( Fig. 4 )\n  criterion: ML-NN as in Methods (rectified hidden layers of 10 and 5 units, or 5 and 3, output\n    exp; L-BFGS; 4 random initialisations geometrically averaged; same inputs as the STM), and the\n    STM, leave-one-cell-out on datasets 1 to 4, correlation and information gain at 40 ms.\n    \"Marginal\" has no threshold in the paper; readings (a) the paper's test (Methods, Statistical\n    analysis), a one-sided Wilcoxon signed rank test of the better model against the STM, finds\n    no significant ML-NN advantage (p >= 0.05) on any dataset; (b) the ML-NN mean exceeds the STM\n    mean by less than the STM's 2 SEM error bar on every dataset. Reproduced when both measures\n    meet a reading for both hidden-layer sizes, or for one size if the paper's choice is read as\n    either; the mean differences are reported.\n- id: fig4-stm-better-than-lnp\n  statement: The STM performs significantly better than a simple LNP model.\n  source: Results, Supervised learning sets benchmark, paragraph 6; Figure 4 legend\n  quote: We found that the STM model performed significantly better than the simple LNP model\n    ( Fig. 4 and Suppl. Fig. 3 )\n  criterion: LNP with exponential nonlinearity on the same inputs (Methods), leave-one-cell-out on\n    datasets 1 to 4, correlation and information gain at 40 ms. Test as in the Figure 4 legend, a\n    one-sided Wilcoxon signed rank test of STM against LNP per dataset, threshold p < 0.05.\n    Reproduced when the STM mean exceeds the LNP mean and the test is significant on all four\n    datasets for correlation and for information gain; partially when it holds on some. Which\n    datasets carry markers in Figure 4 is not readable here.\n- id: stm-insensitive-k-m\n  statement: The STM's performance is not particularly sensitive to the number of components K\n    and quadratic features M (K and M from 1 to 4, grid search on one dataset).\n  source: Methods, Supervised learning in flexible probabilistic models for spike inference,\n    paragraph 4\n  quote: The performance of the algorithm was not particularly sensitive to the choice of these\n    parameters (we evaluated K = 1, … 4 and M = 1, …, 4 in a grid search using one dataset)\n  criterion: The dataset of the grid search is not named; readings, each of datasets 1 to 4.\n    Leave-one-cell-out mean correlation at 40 ms for the 16 (K, M) pairs. \"Not particularly\n    sensitive\" has no threshold; readings (a) the range of the 16 means is smaller than the 2 SEM\n    error bar of the K = 3, M = 2 model; (b) no pair differs from K = 3, M = 2 by a one-sided\n    Wilcoxon signed rank test at p < 0.05. Reproduced when a reading holds on at least one\n    dataset; the result on every dataset is reported.\n- id: fig5a-training-set-saturation\n  statement: STM performance saturates with training sets of 5 to 10 cells on every dataset.\n  source: Results, Supervised learning sets benchmark, paragraph 7; Figure 5a; Figure S4a,b\n  quote: We tested the prediction performance of the STM model with training sets of various sizes\n    and found that it saturated between 5 and 10 cells for all datasets\n  criterion: How training sets of a given size are drawn is not given; reading, for each held-out\n    cell, random subsets of the other cells of the same dataset of each size from 1 to the\n    maximum, repeated over several draws (count not given; 10 is a standard choice), mean\n    correlation over held-out traces at 40 ms. \"Saturated\" has no threshold; readings (a) the\n    mean at 5 to 10 training cells is within the 2 SEM error bar of the full leave-one-out value;\n    (b) at least 90% of the gain from 1 cell to the full set is reached by 10 cells. Dataset 4 has\n    9 cells, so its largest training set is 8. Reproduced when a reading holds on all datasets;\n    partially on most. Relative information gain and AUC (Figure S4a,b) are reported.\n- id: fig5b-training-spikes-saturation\n  statement: Beyond about 10,000 spikes in the training set, STM predictions do not improve much.\n  source: Results, Supervised learning sets benchmark, paragraph 7; Figure 5b; Figure S4c,d\n  quote: In addition, we analyzed the training performance as a function of the number of spikes\n    used for training and found that beyond ~10.000 spikes in the training set predictions do not\n    improve much\n  expected:\n    quantity: training spikes at which performance saturates\n    value: 10000\n    tolerance: 1000\n  criterion: The training sets of fig5a-training-set-saturation, each placed at its spike count;\n    mean correlation as a function of training spikes. Readings as in\n    fig5a-training-set-saturation, with 10,000 spikes in place of 10 cells. The paper notes that\n    large training sets leave few spikes in the test set (Figure 5 legend), so the right end is\n    noisy. Reproduced when a reading holds on the datasets whose training sets exceed 10,000\n    spikes.\n  depends_on:\n  - fig5a-training-set-saturation\n- id: fig5cd-firing-rate-independence\n  statement: The STM's advantage is largely independent of a cell's firing rate within the range\n    of rates sampled.\n  source: Results, Supervised learning sets benchmark, paragraph 7; Figure 5c,d; Figure S4e\n  quote: Finally, the superior performance of the STM was largely independent of the firing rate\n    of the neuron within the limited range of firing rate in our sample of cells ( Fig. 5c,d and\n    Suppl. Fig. 4e )\n  criterion: Per trace, correlation and relative information gain at 40 ms against mean firing\n    rate, traces of datasets 1 to 4 pooled (Figure 5c legend, dots per trace). For each algorithm\n    a Gaussian process regression with a Gaussian (RBF) kernel, width by maximum likelihood\n    (scikit-learn; Methods, Statistical analysis); a noise term is not mentioned, and a white\n    noise kernel is the reading needed for noisy per-trace values. Reproduced when the STM's GP\n    mean is the highest of all algorithms over at least 90% of the sampled firing rate range for\n    correlation and for relative information gain; the range where it is not is reported. The\n    90% figure is this file's reading of \"largely\", none being given. In Figures 5b and 5c the\n    VP10 and VP09 hyperparameters are inferred by the algorithms themselves (Methods, VP10 and\n    VP09, which say Fig. 5b-c, read as 5c-d).\n- id: fig6-generalization\n  statement: Trained on three datasets and tested on the fourth, the STM still performs better\n    than the other algorithms, including on the GCaMP6 dataset when trained only on the three OGB-1\n    datasets.\n  source: Results, Generalization of performance to new datasets, paragraph 2; Figure 6b,c; Figure\n    S5a\n  quote: The STM algorithm still showed better performance than the other algorithms ( Fig. 6b,c\n    and Suppl. Fig. 5a ), including superior performance on the GCamp6 dataset when trained solely\n    on the three OGB datasets ( Fig. 6b,c )\n  criterion: For each of datasets 1 to 4, all algorithms trained (or their hyperparameters chosen)\n    on all cells of the other three and tested on every cell of the held-out one; correlation and\n    information gain at 40 ms. Algorithm subset per open detail 4. Reproduced when the STM has the\n    highest mean correlation and information gain on all four held-out datasets, dataset 3 among\n    them; partially when on dataset 3 and some others. The one-sided Wilcoxon signed rank test\n    against the next best competitor is reported per dataset; Figure S5a marks some AUC\n    comparisons not significant, and AUC is reported, not judged.\n- id: fig7de-awake-generalization\n  statement: The STM trained on all anesthetized and ex vivo data (75 traces from 70 cells)\n    performs better than or comparably to the other algorithms on the awake GCaMP6s data (15 traces\n    from 6 cells).\n  source: Results, Generalization of performance to new datasets, paragraph 3; Figure 7d,e;\n    Figure S5b\n  quote: Overall, the STM trained on all neurons recorded in anesthetized animals or ex-vivo retina\n    (n=75 traces from 70 cells) performed better than or comparable to the other algorithms on the\n    awake data recorded using GCamp6s (n=15 traces from 6 cells; Fig. 7d,e and Suppl. Fig. 5b )\n  criterion: Training on all traces of datasets 1 to 4, testing on dataset 5; algorithm subset per\n    open detail 4. \"Better than or comparable\" is judged per measure (correlation, information\n    gain) by the paper's test: reproduced when no competitor has a higher mean that is\n    significantly above the STM by the one-sided Wilcoxon signed rank test at p < 0.05 (n = 15\n    traces), for both measures; not reproduced when one is. Means and tests are reported.\n- id: fig7f-motion-no-impairment\n  statement: In the awake data, splitting recordings into moving (410.1 s) and stationary\n    (2056.9 s) periods, the STM performs equally in both, with correlation 0.27 +- 0.03 against\n    0.27 +- 0.02 (mean +- SEM).\n  source: Results, Generalization of performance to new datasets, paragraph 3; Figure 7f\n  quote: In addition, when we split the data into parts with and without motion (410.1 s vs. 2056.9\n    s), we found that the STM model’s performance was not impaired during periods where the mouse\n    moved ( Fig. 7f , correlation 0.27±0.03 vs. 0.27± 0.02, mean ± SEM)\n  expected:\n  - quantity: moving time\n    value: 410.1\n    tolerance: 41\n    unit: s\n  - quantity: stationary time\n    value: 2056.9\n    tolerance: 205.7\n    unit: s\n  - quantity: STM correlation, moving periods\n    value: 0.27\n    tolerance: 0.03\n  - quantity: STM correlation, stationary periods\n    value: 0.27\n    tolerance: 0.02\n  criterion: Motion from ball velocity, moving where it reaches 0.5 cm/s, with at least 5 s before\n    and after each detection also moving (Supplementary Experimental Procedures, GCaMP6). STM\n    predictions as in fig7de-awake-generalization. Open readings for the correlation of a\n    discontinuous period set, (a) per trace over its concatenated moving (or stationary) 40 ms\n    bins; (b) per contiguous period, then averaged; and for the unit of the mean and SEM, (i)\n    traces, (ii) cells. A claim of absence; the paper reports no test, only mean +- SEM.\n    Reproduced when, under a reading, both means are within tolerance and the moving mean is not\n    below the stationary mean by more than the larger SEM; not reproduced when it is. Needs the\n    ball velocity; without it the claim is blocked.\n  depends_on:\n  - fig7de-awake-generalization\n- id: figs6-svoboda-on-par\n  statement: On three single-cell (high zoom) GCaMP datasets of the Svoboda lab, the STM, trained\n    on the other two and datasets 1 to 4, performs well and on a par with VP10 in all three\n    measures.\n  source: Results, Generalization of performance to new datasets, paragraph 4; Figure S6\n  quote: The STM algorithm performed well and on a par with VP10 regarding all three measures used\n    for evaluation ( Suppl. Fig. 6 )\n  data: elsewhere\n  where: The GENIE data of the Svoboda lab on crcns.org (Methods, Dataset from Svoboda lab; cited\n    as Svoboda 2014, no identifier given); by its description CRCNS cai-1, version to be pinned by\n    the author\n  criterion: GCaMP5 (9 cells), GCaMP6f (11) and GCaMP6s (9), with 2735, 4536 and 2123 spikes\n    (Methods). PCA keeps 99% of the variance for these data (Methods, Supervised learning). For\n    each of the three, the STM trained on the other two plus datasets 1 to 4 and tested on it;\n    VP10 with hyperparameters by cross-validation as elsewhere. \"On a par\" is judged by the paper's\n    test (Figure S6 legend): reproduced when for each measure (correlation, information gain, AUC)\n    and dataset the one-sided Wilcoxon signed rank test between the better of the two and the\n    other is not significant at p < 0.05, or the STM is the better; partially when this fails on\n    a minority of the nine cases.\n- id: discussion-correlation-ceiling\n  statement: At 40 ms resolution the best correlation between inferred and real spike rates is\n    0.4 to 0.6 depending on the dataset, with substantial variability between cells.\n  source: Discussion, paragraph 4; Figure 5c,d\n  quote: Interestingly, our evaluation shows that the correlation between inferred and real spike\n    rates obtained at a temporal resolution of 40 ms is at best 0.4–0.6, depending on the dataset\n    with substantial variability between cells ( Fig. 5c–d )\n  expected:\n  - quantity: lowest per-dataset mean correlation of the best algorithm\n    value: 0.4\n    tolerance: 0.04\n  - quantity: highest per-dataset mean correlation of the best algorithm\n    value: 0.6\n    tolerance: 0.06\n  criterion: For each of datasets 1 to 4, the highest mean correlation over traces among the\n    algorithms at 40 ms with leave-one-cell-out (the Figure 2a values). Reproduced when every one\n    of the four values lies in 0.36 to 0.66 (the range widened by 10% of each bound); partially\n    when three do. The spread of per-trace correlations of the best algorithm is reported.\n  depends_on:\n  - fig2a-stm-best-correlation\n- id: fig8b-simulated-performance\n  statement: On data simulated from a simple biophysical model, algorithms built on that or a\n    similar generative model (PP13, VP10, YF06) perform well, as do OD13 and VP09, the weakest on\n    real data; the STM is among the best, and SI08 is not.\n  source: Results, Comparisons on artificial data, paragraph 1; Figure 8b\n  quote: Not surprisingly, we found that all algorithms based on this or a similar generative model\n    ( PP13 , VP10 , YF06 ) performed well. Interestingly, even the algorithms that performed least\n    well for the real data ( OD13 , VP09 ) showed good performance on the artificial data. The STM\n    model was among the top-performing algorithms, in contrast to the other supervised learning\n    algorithm ( SI08 )\n  criterion: Uses simulated data only, not the dataset. Simulation (Methods, Generation of\n    artificial data) of 20 traces at 100 Hz, spikes Poisson per bin at a rate drawn between 0 and\n    400 spikes/s per cell, calcium by an exponential kernel with gamma 0.98, fluorescence with a =\n    100, b = 1 and Poisson noise. Open: trace length; the rate distribution (read as uniform); how\n    a and b enter (reading, F = Poisson(a C + b) as the Methods' \"adding Poisson noise\", or the\n    Vogelstein et al. 2010 form F = a C + b plus Gaussian noise); whether 400 is per second (as\n    printed) or another unit. Same leave-one-out evaluation, correlation and information gain at\n    40 ms. \"Good\" and \"top\" are judged by rank of the mean correlation among the seven\n    algorithms; reproduced when the STM is in the top three, SI08 is ranked below the STM, and\n    PP13, VP10, YF06, OD13 and VP09 all rank above SI08. Depends on open detail 1.\n- id: fig8c-simulation-not-predictive\n  statement: Performance on simulated data does not predict performance on real data.\n  source: Results, Comparisons on artificial data, paragraph 1; Figure 8c; Discussion, paragraph 4\n  quote: A direct comparison of the performance on the simulated dataset and the experimental data\n    clearly illustrates that the former is not a good predictor of the latter ( Fig. 7c )\n  criterion: Per algorithm, mean correlation on the simulated data (fig8b-simulated-performance)\n    against mean correlation over all cells of datasets 1 to 4 (Figure 8c legend). The paper gives\n    no statistic; readings (a) the Spearman rank correlation across the algorithms is not\n    significant at p < 0.05; (b) the ranking reverses for at least the pairs the text names, OD13\n    and VP09 above SI08 on simulated data and below it on real data. Reproduced when both\n    readings hold; partially when one does. The \"Fig. 7c\" of the quote is Figure 8c (header).\n  depends_on:\n  - fig2a-stm-best-correlation\n  - fig8b-simulated-performance\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/theis-2016.yaml paper/10.1016-j.neuron.2016.04.014.txt; grep -nE "^[^#]*[^'\"]: [^|>]" claims/theis-2016.yaml | grep -vE "^\s*[0-9]+:\s*-?\s*[a-z_]+: " | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd claims && python - <<'EOF'
p='theis-2016.yaml'; s=open(p).read()
reps=[("by the paper's test: reproduced when no competitor","by the paper's test. Reproduced when no competitor"),
("test (Figure S6 legend): reproduced when","test (Figure S6 legend). Reproduced when"),
("Poisson noise. Open: trace length;","Poisson noise. Open details are the trace length;"),
("""  criterion: '"VF06" is read as YF06""","""  criterion: The "VF06" of the quote is read as YF06"""),
("""with mean correlation per bin width: "similar" at low rates""","""with mean correlation per bin width, "similar" at low rates"""),
("""mean lies within the STM''s 2 SEM""","""mean lies within the STM's 2 SEM"""),
("""the paper''s error bars""","""the paper's error bars"""),
("""implementation the paper did not publish.'""","""implementation the paper did not publish."""),
]
for a,b in reps:
    assert a in s, a; s=s.replace(a,b)
open(p,'w').write(s)
EOF
cd .. && python tools/claims_check.py claims/theis-2016.yaml paper/10.1016-j.neuron.2016.04.014.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "—\|rather" claims/theis-2016.yaml; grep -nE "^ +[^#-][^:]*[a-z)'\"]: " claims/theis-2016.yaml | grep -vE "^[0-9]+: +(- )?[a-z_]+: " ; python -c "
import yaml;d=yaml.safe_load(open('claims/theis-2016.yaml'));print(len(d['claims']), sum('criterion' in c for c in d['claims']), sum(len(c.get('statistics',[])) for c in d['claims']), sum('statistics' in c for c in d['claims']))"
```

```
23 23 6 3
```

**Agent**

I wrote `claims/theis-2016.yaml` with 23 claims. The quote checker reports 23 claims, 23 quotes, 12 statistical values and 0 problems. Nothing is committed.

**Text read**
- **Main paper:** the accepted author manuscript from PubMed Central (PMC4888799), with Results, Discussion, Methods, the legends of Figures 1 to 8, and Tables 1 and 2.
- **Supplement:** the publisher's Supplemental Information (mmc1.pdf), read as text: the legends of Figures S1 to S6 and the Supplementary Experimental Procedures.
- **Code:** github.com/lucastheis/c2s at commit 9f12398. It holds only the STM method (the paper's new algorithm): preprocessing, training, leave-one-cell-out and evaluation. It has no code for the other algorithms, the figures, the statistics, the training-set-size analysis or the simulations.

**Counts**
- 23 claims, all with quotes and all with criteria.
- 3 claims have statistics: 6 entries, all 95% confidence intervals (the correlation, information-gain and AUC differences). These give the 12 values the checker counted.
- 8 claims have expected values.
- One claim is `data: elsewhere`: the Svoboda lab data, which by its description is CRCNS cai-1. The paper gives no identifier for it.
- The simulated-data claim (Fig. 8b) does not use the dataset.

**Details left open, and the readings named**
1. **Competitor algorithms.** The parameter grids for VP10 (54 sets), YF06 (66 sets), OD13 and SI08 are not listed, and the paper published no code for PP13, YF06 or SI08. Readings: (a) public implementations of the same methods with grids over the named parameters; (b) compare against VP10, VP09 and OD13 only.
2. **"Next best competitor"** in the Wilcoxon test is read as the one with the highest mean in that dataset.
3. **"Across all recordings"** is read as the 75 traces pooled. For the information-gain improvement the summary is open: (a) median of per-trace differences; (b) pooled relative gain, bootstrapped; (c) mean of the per-dataset differences.
4. **Algorithm subsets in Figs. 6, 7 and S5** are named only in figure legends I could not read. Readings: (a) all seven algorithms; (b) at least SI08, PP13, VP10 and YF06.
5. **Table 1 firing rate:** (a) total spikes over total time; (b) mean of per-trace rates.
6. **Thresholds the paper doesn't give,** each with a 2 SEM reading and a test-based reading:
   - "marginal" gain of the neural network over the STM;
   - "saturated" performance with 5 to 10 training cells and with about 10,000 training spikes;
   - "not particularly sensitive" to the STM settings K and M;
   - "largely independent" of firing rate (90% of the rate range, my reading).
7. **Other open points:**
   - The bin width where correlation reaches 0.4: linear or log interpolation.
   - Correlation during moving periods: concatenated bins or per period, with means over traces or over cells.
   - How "STM+" (an SVM on the STM features) is built.
   - Bootstrap and subset-draw counts.
   - The simulation details: trace length, rate distribution, the noise model, and the "0 to 400 spikes per second" as printed.

**Missing from the paper or the run**
- The main paper's PDF was not supplied, so the significance markers and bar heights of Figures 2 to 8 could not be read. No claim rests on them, and the Wilcoxon outcomes are reported, not matched.
- The supplement PDF could not be rendered here (no poppler), so the algorithm subsets of Figures 6, 7 and S5 stay open (item 4).
- **Inconsistencies in the paper:**
  - The awake claim says the training data were 75 traces from 70 cells, where Table 1 gives 67 cells.
  - The Results cite "Fig. 7" for the artificial data, which is Figure 8.
  - The text reads "VF06" for YF06.
  - The Methods write "Fig. 5b–c" where 5c–d seems meant.
- **Limits of the deposit** (from the archive's description of cai-3):
  - cai-3 holds a subset of the paper's cells: 11, 21, 13, 6 and 9 recordings for datasets 1 to 5, against the paper's 16, 31, 19, 9 and 15.
  - It lists no ball velocity, which the moving-versus-stationary claim (Fig. 7f) needs.

The author still has to confirm both from the data.

## End of run

24 turns, 5 minutes, $1.78 at API prices, result: success.
