# gaston-2023 · verifier-1 · run 52678998842

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '/\.' | xargs ls -la; cat *.y*ml *.json 2>/dev/null | head -c 40000
```

```
<persisted-output>
Output too large (39.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/4321867a-4e8c-4404-9475-3e581141f0f1/tool-results/besudgwm5.txt

Preview (first 2KB):
-rw-r--r-- 1 runner runner  16035 Dec 30 06:30 ./analysis.py
-rw-r--r-- 1 runner runner  87230 Dec 30 06:30 ./continuous_speech.ipynb
-rw-r--r-- 1 runner runner  46124 Dec 30 06:30 ./gaston-2023.yaml
-rw-r--r-- 1 runner runner  16075 Dec 30 06:30 ./meg.py
-rw-r--r-- 1 runner runner  76880 Dec 30 06:49 ./paper/10.1162-nol_a_00084.txt
-rw-r--r-- 1 runner runner 752924 Dec 30 06:30 ./single_words.ipynb
-rw-r--r-- 1 runner runner  12270 Dec 30 06:30 ./stimuli.py
-rw-r--r-- 1 runner runner  22973 Dec 30 06:30 ./trf.py
# Claims for Gaston, Brodbeck, Phillips & Lau (2023), Neurobiology of Language 4(1), 29-52,
# "Auditory Word Comprehension Is Less Incremental in Isolated Words", doi:10.1162/nol_a_00084.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The published article as served by PubMed Central (PMC10205071, JATS flattened to text):
# main text, Methods and figure legends. The article cites no supplement. No PDF and no figure images
# were available, so nothing here is read off a figure. The bioRxiv preprint (2021.09.09.459631) was
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 24000 gaston-2023.yaml
```

```
# Claims for Gaston, Brodbeck, Phillips & Lau (2023), Neurobiology of Language 4(1), 29-52,
# "Auditory Word Comprehension Is Less Incremental in Isolated Words", doi:10.1162/nol_a_00084.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The published article as served by PubMed Central (PMC10205071, JATS flattened to text):
# main text, Methods and figure legends. The article cites no supplement. No PDF and no figure images
# were available, so nothing here is read off a figure. The bioRxiv preprint (2021.09.09.459631) was
# not read.
#
# Code read. The article points to https://osf.io/u56ea/ for its analysis code. That page holds the
# stimulus table (item_data_from_MALD.txt), the probe list (probes.txt) and the two Presentation
# scripts. Its wiki sends the reader for the analysis code to
# https://github.com/christianbrodbeck/TRF-Tools, read at commit
# 238081a43f05d333b723bca9d3f5373c3c1c8a0a (2022-06-17, the state of the default branch when the wiki
# was last edited, 2022-09-23). TRF-Tools is a general toolbox. It holds no script of this study: no
# experiment definition, no list of model names or parameters, no participant list, no ICA selection,
# no cohort calculation and no stored result. Its defaults are cited below as "the code". Also read:
# Eelbrain v0.34 (commit dc8b464d9a649abfc649860fd46dfdc31e35ef0e), the version the Methods name, and
# the Methods of Brodbeck et al. (2022b, eLife 11:e72056, PMC8830882), to which this paper refers
[... 335 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24001 gaston-2023.yaml
```

```
or "large", which the paper does not define.
- id: fig3b-effect-size-entropy-single
  statement: In the same region, the effect size of cohort entropy in single words is not large (d =
    0.39).
  source: Results, paragraph 4; Figure 3B
  quote: "but for entropy only in connected speech ( d = 1.72) and not in single words ( d = 0.39)."
  data: with_inputs
  expected:
    quantity: Cohen's d of entropy predictive power in the ROI, single words
    value: 0.39
    tolerance: 0.039
  criterion: As fig3b-effect-size-surprisal-single, for entropy. Reproduced when d is within tolerance
    under one reading of D5 and D7. Partially reproduced when it is outside tolerance and below 0.8,
    the usual bound for "large", which the paper does not define.
- id: fig3-roi-hemispheres-single
  statement: In single words, the predictive power in the region of interest does not differ between the
    left and right hemispheres, for surprisal or for entropy.
  source: Results, paragraph 4
  quote: This value did not differ between the left and right hemisphere ROIs in any of the four categories
    (surprisal/entropy, single words/continuous speech; all t ≤ 1.74, p ≥ 0.110)
[... 348 more lines not kept]
```

**Agent calls Bash**

```bash
cat analysis.py
```

**Agent calls Bash**

```bash
cat meg.py
```

```
"""Streaming and preprocessing of the MEG recordings, source localization on the scaled fsaverage brain, and labels.

The steps are those of Gaston et al. (2023), Methods, Data Preprocessing, quoted at each function. Files are read from
OpenNeuro snapshots at their versioned addresses, into memory.
"""
import io
import json
import struct
import threading
import warnings
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

import mne
import numpy as np
import pandas as pd
import requests
from scipy.signal import find_peaks, resample_poly
[... 299 more lines not kept]
```

```
"""The analysis of one participant, and the tests over participants, for the notebooks of this entry.

`prepare_words` and `prepare_audiobook` take a recording from the archive to a source operator and cleaned sensor data
(run in worker processes); `fit_words` and `fit_audiobook` fit the models (Methods, mTRF analysis).
"""
import json
import multiprocessing
import zlib
from concurrent.futures import ProcessPoolExecutor

import mne
import numpy as np
from threadpoolctl import threadpool_limits

import meg
import stimuli as st
import trf

KEY = "gaston-2023"
SPAWN = multiprocessing.get_context("spawn")     # the fits use OpenMP threads, which do not survive a fork
[... 316 more lines not kept]
```

**Agent calls Bash**

```bash
cat stimuli.py
```

**Agent calls Bash**

```bash
cat trf.py
```

```
"""The stimuli and the predictors of Gaston et al. (2023), Methods, Predictors for neural data.

Outside sources, each pinned:
- word recordings and forced alignments of the Massive Auditory Lexical Decision database (Tucker et al. 2019),
  University of Alberta, doi:10.7939/r3-v0jr-rr12 (MALD1_rw.zip) and doi:10.7939/r32n4zz8j (words.zip);
- stimulus and probe tables of the paper, https://osf.io/u56ea/ ;
- SUBTLEX-US word counts (Brysbaert & New 2009), github.com/words/subtlex-word-frequencies at a commit;
- CMU Pronouncing Dictionary 0.7b (Weide 1994), github.com/Alexir/CMUdict at a commit.
"""
import hashlib
import io
import json
import multiprocessing
import pickle
import re
import wave
import zipfile
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

[... 273 more lines not kept]
```

```
"""Boosting of temporal response functions, and mass-univariate tests with TFCE, fast enough for a notebook.

The algorithm is `boost` of Eelbrain 0.34 (eelbrain/_trf/_boosting.py, commit
dc8b464d9a649abfc649860fd46dfdc31e35ef0e), the software and version the Methods name. Parameters are those of the
claims file ("TRF"): lags -100 to 1000 ms (end excluded) at 100 Hz, 50 ms Hamming basis, y and x centred and divided by
the mean absolute value, step (delta) 0.005, selective stopping after the first increase of the validation error, one
test partition and one validation partition at a time.

Two solvers follow the same steps and differ in the error they minimise:

- `boost_l1`, the l1 error of the paper. The change of the error with each possible step is kept up to date from the
  samples whose residual changes sign, where Eelbrain computes it again over all samples. The second-order part of the
  change is estimated from the density of the residual at 0 to rank the steps, and the `N_EXACT` best steps are then
  compared by their exact error, so the chosen step can differ from Eelbrain's only between near ties.
- `boost_l2`, the squared error, from the covariance matrices of the predictors and the response. It is some hundred times
  faster and is a substitution for the paper's l1 error (a deviation).

`reference_boost` is a plain transcription of Eelbrain's loop, to check both.
"""
import numpy as np
[... 532 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n=== [{i}] {c['cell_type']}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])) or str(o.get('evalue',''))
        print('--- OUT'); print(t[:9000])
E
python3 $TMPDIR/d.py single_words.ipynb > $TMPDIR/s.txt; python3 $TMPDIR/d.py continuous_speech.ipynb > $TMPDIR/c.txt; wc -c $TMPDIR/*.txt; head -c 28000 $TMPDIR/s.txt
```

```
32454 /tmp/claude-1001/c.txt
 68548 /tmp/claude-1001/s.txt
101002 total

=== [0] markdown
# Gaston et al. (2023): cohort surprisal and entropy in responses to isolated words

Tests the single-word claims of Gaston, Brodbeck, Phillips and Lau (2023), "Auditory Word Comprehension Is Less Incremental in Isolated Words", Neurobiology of Language 4(1), 29-52, [doi:10.1162/nol_a_00084](https://doi.org/10.1162/nol_a_00084), on [OPENNEURO:ds004276](https://openneuro.org/datasets/ds004276/versions/1.1.0), snapshot 1.1.0 (doi:10.18112/openneuro.ds004276.v1.1.0). The continuous-speech claims are in `continuous_speech.ipynb`.

**Version.** The paper cites snapshot 1.0.0. This attempt pins 1.1.0, the newest, which by its own CHANGES file repairs corrupted MEG files and adds the word of each trial, the head positions and the scaling of the template brain. Without the last two the source localization of the paper could not be repeated. The cell `finding-versions` lists what changed.

**Claims file.** `claims/gaston-2023.yaml`, written from the published article (PubMed Central), its OSF page and the toolbox it names. Names such as D4 refer to its opening comment.

**How the models are fitted.** The paper fits models by boosting on the l1 error at every source. Here that is done, with the same algorithm, in the region of interest (184 sources). At the other sources of the maps the same algorithm minimises the squared error, which is some fifty times faster; the l1 error at all 3,317 sources of 18 participants would take more than two hours for one set of three models. Both are shown in the region of interest.

| Claim | Status |
|---|---|
| behavior-probe-accuracy-all | blocked, 5 of the 23 participants are not in the dataset |
| results-exclusions-do-not-matter | blocked, the participants excluded for accuracy are not in the dataset |
| behavior-probe-accuracy-included | tested |
[... 409 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 $TMPDIR/s.txt | head -c 26000
```

```
1  1002.47  [0.96, 1.0, 1.13]   0.361    0.025    89.614       0
largest correlation between the first channel of two recordings (10 min): 0.036


=== [18] markdown
With the predictors moved by 60 s against the recording, the best correlation of any source in the region of interest falls from 0.17 to 0.47 down to about 0.03 or less in every participant, so the event times and the recordings share a clock. No two recordings are the same. One channel (MEG 056) is flat in every recording and is dropped.

=== [19] markdown
### methods-full-model-performance

> At the best current dipole, the full model explained 2.9% of the variability of the source-localized responses in held-out data, and the correlation of predicted with measured responses reached 0.25.

Materials and Methods, Overall model performance.

=== [20] code
def best(key, solver, metric):
    m = np.array([r[key, "full", solver][metric] for r in results.values()]).mean(0)
    reg = T.region if len(m) == len(T.region) else T.region[T.rois["stg+hg"]]
    return m.max(), reg[m.argmax()]
for key in ("main", "power"):
[... 405 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +54001 $TMPDIR/s.txt
```

```
}) {what}, {label}, {name}: mono t(17) = {a.statistic:.2f}, p = {a.pvalue:.3f}; multi t(17) = {b.statistic:.2f}, p = {b.pvalue:.4f}")
--- OUT
monosyllabic words: {'a': 436, 'b': 435} (paper: 453)
(a) NumSylls of the table, stg, l1 norm: mono t(17) = 1.27, p = 0.220; multi t(17) = 4.11, p = 0.0007
(a) NumSylls of the table, stg, squares: mono t(17) = 1.04, p = 0.315; multi t(17) = 3.28, p = 0.0045
(a) NumSylls of the table, stg+hg, l1 norm: mono t(17) = 1.42, p = 0.174; multi t(17) = 3.99, p = 0.0009
(a) NumSylls of the table, stg+hg, squares: mono t(17) = 1.07, p = 0.300; multi t(17) = 3.26, p = 0.0046
(b) one vowel in a CMU pronunciation, stg, l1 norm: mono t(17) = 1.23, p = 0.237; multi t(17) = 4.01, p = 0.0009
(b) one vowel in a CMU pronunciation, stg, squares: mono t(17) = 1.04, p = 0.312; multi t(17) = 3.34, p = 0.0039
(b) one vowel in a CMU pronunciation, stg+hg, l1 norm: mono t(17) = 1.35, p = 0.196; multi t(17) = 3.93, p = 0.0011
(b) one vowel in a CMU pronunciation, stg+hg, squares: mono t(17) = 1.04, p = 0.311; multi t(17) = 3.34, p = 0.0039


=== [44] markdown
### The response to surprisal

The TRF of surprisal in the full model, in standardized units (the default of the authors' toolbox), each weight spread by the 50 ms basis window, in the mirror-symmetric region where surprisal improves the model. These sources reach beyond the region of interest, so the TRFs are those fitted on the squared error; the first lines compare them with the l1 fits where both exist.

=== [45] code
times = np.arange(trf.LAG0, trf.LAG1) * 10
[... 213 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 $TMPDIR/c.txt
```

```
=== [0] markdown
# Gaston et al. (2023): the comparison with continuous speech

Tests the claims of Gaston, Brodbeck, Phillips and Lau (2023), [doi:10.1162/nol_a_00084](https://doi.org/10.1162/nol_a_00084), that use the audiobook recordings of Brodbeck et al. (2022), alone or against the single words of [OPENNEURO:ds004276](https://openneuro.org/datasets/ds004276/versions/1.1.0), snapshot 1.1.0 (chosen as explained in `single_words.ipynb`).

**The audiobook data.** The paper gives them as Dryad doi:10.5061/dryad.nvx0k6dv0, whose files need an account (requests without a token are refused). The same recordings are public on OpenNeuro as [ds007870](https://openneuro.org/datasets/ds007870/versions/1.3.4), "Appleseed Audiobook MEG", snapshot 1.3.4, the newest and the one that takes its ICA files from the Dryad deposit. The cell tagged `sanity` shows that it has the phoneme counts the paper prints.

**Method.** As in `single_words.ipynb`, with four partitions for the whole audiobook and five for segments 5 and 6. The ICA components removed are the authors' own, stored with the data. The spectrograms are the archive's, 256 channels from 20 to 5000 Hz. Effects in the region of interest use the paper's l1 error; the maps use the squared error.

| Claim | Status |
|---|---|
| results-predictor-correlation-continuous | tested |
| fig3-roi-hemispheres-continuous | tested |
| fig3d-continuous-surprisal, fig3d-continuous-entropy, fig3-continuous-surprisal-entropy-equal | tested |
| fig3c-effect-sizes-continuous, fig3bc-ratio-higher-continuous | tested |
| fig4-effect-sizes-matched, fig4-ratio-higher-matched | tested |
| all others | in `single_words.ipynb` |

=== [1] code
import tempfile, time, warnings
[... 450 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/c.txt; grep -n -iE "smooth|segment|correct|hands|one participant|partition|ROI|region of interest|upward|half|power 0|log|exclud|osf|github" paper/*.txt | cut -c1-900 | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +31300 $TMPDIR/c.txt
```

```
ve 0), entropy d = 1.71 (12 of 12)
stg+hg squares main   fitted on l2: surprisal d = 1.34 (12 of 12 above 0), entropy d = 1.61 (12 of 12)
stg+hg squares power  fitted on l2: surprisal d = 1.13 (12 of 12 above 0), entropy d = 1.36 (11 of 12)
stg+hg squares stress fitted on l2: surprisal d = 1.43 (12 of 12 above 0), entropy d = 1.54 (11 of 12)


=== [28] markdown
### fig4-ratio-higher-matched

> With the number of phonemes matched, the ratio of the predictive power of entropy to that of surprisal is still higher in continuous speech than in single words.

Results, paragraph 5; Figure 4.

=== [29] code
compare("matched")
--- OUT
stg    l1 norm  continuous M = 1.15, SD = 0.98; single words M = 0.34, SD = 0.58; t(28) = 2.89, p = 0.0074; medians 1.16 and 0.14
stg    squares  continuous M = 1.05, SD = 0.88; single words M = 0.38, SD = 0.63; t(28) = 2.45, p = 0.0209; medians 1.04 and 0.23
stg+hg l1 norm  continuous M = 1.16, SD = 1.04; single words M = 0.31, SD = 0.57; t(28) = 2.91, p = 0.0071; medians 1.09 and 0.11
stg+hg squares  continuous M = 1.08, SD = 0.96; single words M = 0.33, SD = 0.61; t(28) = 2.60, p = 0.0147; medians 0.99 and 0.16
```

**Agent calls Bash**

```bash
grep -n -iE "^ *(Data Prep|MATERIALS|RESULTS|DISCUSSION|Predictors for|mTRF)" paper/*.txt; python3 - <<'E'
import re,glob
t=open(glob.glob('paper/*.txt')[0]).read()
i=t.find('Data Preprocessing'); print(t[i-3500:i+16500])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import glob
t=open(glob.glob('paper/*.txt')[0]).read()
import re
for m in re.finditer(r'responded accurately to at least',t): print(t[m.start()-1200:m.start()+12500]); break
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,urllib.request
def q(d,t):
    r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":'{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size urls}}}'%(d,t)}).encode(),headers={"Content-Type":"application/json"})
    return json.load(urllib.request.urlopen(r))["data"]["snapshot"]["files"]
for t in ("1.1.0","1.0.0"):
    f=q("ds004276",t); print(t,len(f),sorted({x["filename"].split("/")[0] for x in f}))
    for x in f:
        if x["filename"] in("README","participants.tsv","dataset_description.json","README.md","CHANGES"): print(x["filename"]);print(urllib.request.urlopen(x["urls"][0]).read().decode()[:3500])
E
```

```
1.1.0 261 ['.datalad', '.gitattributes', 'CHANGES', 'README', 'datacite.yml', 'dataset_description.json', 'derivatives', 'meg.json', 'participants.json', 'participants.tsv', 'sub-001', 'sub-002', 'sub-003', 'sub-004', 'sub-005', 'sub-006', 'sub-007', 'sub-008', 'sub-009', 'sub-010', 'sub-011', 'sub-012', 'sub-013', 'sub-014', 'sub-015', 'sub-016', 'sub-017', 'sub-018', 'sub-emptyroom']
CHANGES
1.1.0 2026-08-18
  - fixed corrupted MEG files
  - added words to events.tsv
  - added template brain scaling parameters and trans files
1.0.0 2022-09-23
  - raw data & basic info

README
# Auditory single word recognition in MEG

This dataset is described in Gaston et al. (2022).

Stimuli and TextGrids are available from the Massive Auditory Lexical Decision database (Tucker et al., 2019).

Converted to BIDS using MNE-BIDS (Appelhoff et al., 2019; Niso et al., 2018).


# References
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/ext; cd $TMPDIR/ext
curl -sL -o e.py https://raw.githubusercontent.com/christianbrodbeck/Eelbrain/dc8b464d9a649abfc649860fd46dfdc31e35ef0e/eelbrain/_trf/_boosting.py; curl -sL -o opt.pyx https://raw.githubusercontent.com/christianbrodbeck/Eelbrain/dc8b464d9a649abfc649860fd46dfdc31e35ef0e/eelbrain/_trf/_boosting_opt.pyx
curl -sL -o edge.py https://raw.githubusercontent.com/christianbrodbeck/TRF-Tools/238081a43f05d333b723bca9d3f5373c3c1c8a0a/trftools/neural/_edge_detector.py
curl -sL https://codeload.github.com/christianbrodbeck/TRF-Tools/tar.gz/238081a43f05d333b723bca9d3f5373c3c1c8a0a | tar xz
wc -l e.py opt.pyx edge.py; cat edge.py; grep -rnE "MNE-0|fixed-|depth" --include=*.py TRF-Tools* | head -20; grep -n "def boost\|selective\|best_iter\|argmin\|failed\|scale_data" e.py | head -60; grep -n "selective\|best_\|argmin\|return" opt.pyx|head -60
python3 -c "import numba,mne,numpy;print(numba.__version__,mne.__version__)"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,urllib.request,re
def q(d,t):
    r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":'{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size urls}}}'%(d,t)}).encode(),headers={"Content-Type":"application/json"})
    return json.load(urllib.request.urlopen(r))["data"]["snapshot"]["files"]
f=q("ds007870","1.3.4"); print(len(f))
for x in f:
    n=x["filename"]
    if n in("README","README.md","CHANGES"): print(n);print(urllib.request.urlopen(x["urls"][0]).read().decode()[:6000])
print(sorted({re.sub(r'sub-\d+|\d+b?','#',x["filename"]) for x in f if not x["filename"].startswith("sub-")})[:80])
E
python3 - <<'E'
import yaml,re,glob
t=open(glob.glob('paper/*.txt')[0]).read(); n=lambda s:re.sub(r'\W+','',s).lower()
c=yaml.safe_load(open('gaston-2023.yaml'))['claims']; print(len(c))
for x in c:
    print(n(x['quote']) in n(t), x['id'])
E
```

Result: not kept, because it reads the paper's text.

**Agent**

The quotes in the claims file match the paper, and the edge detector matches TRF-Tools. Next I'm checking the boosting loop against the Eelbrain source.

**Agent calls Bash**

```bash
cd $TMPDIR/ext; sed -n 955,1070p e.py; sed -n 465,530p e.py; grep -n "mean(\|skip_failed" e.py; grep -rn "gammatone_bank" -A60 TRF-Tools*/trftools/_ndvar/*.py TRF-Tools*/trftools/dsp/*.py 2>/dev/null | head -90; pip download numba >/dev/null 2>&1; python3 -m venv v && v/bin/pip -q install numba scipy numpy 2>&1 | tail -2
```

**Agent calls Bash**

```bash
cd $TMPDIR/ext; grep -rn "gammatone" TRF-Tools* --include=*.py -il; python3 - <<'E'
import json,urllib.request
def q(d,t):
    r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":'{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size urls}}}'%(d,t)}).encode(),headers={"Content-Type":"application/json"})
    return json.load(urllib.request.urlopen(r))["data"]["snapshot"]["files"]
for x in q("ds007870","1.3.4"):
    if "predictors" in x["filename"]: print(x["filename"],x["size"])
E
```

```
delta_error_func = DELTA_ERROR_FUNC[error]
    error = ERROR_FUNC[error]
    n_stims, n_times = x.shape
    assert y.shape == (n_times,)
    i_start = np.min(i_start_by_x)
    n_times_trf = np.max(i_stop_by_x) - i_start
    h = np.zeros((n_stims, n_times_trf))
    # buffers
    y_error = y.copy()
    new_error = np.empty(h.shape)
    new_error.fill(np.inf)  # ignore values outside TRF
    new_sign = np.empty(h.shape, np.int8)
    x_active = np.ones(n_stims, dtype=np.int8)

    # history
    best_test_error = np.inf
    history = []
    i_stim = i_time = delta_signed = None
    best_iteration = 0
    # pre-assign iterators
[... 170 more lines not kept]
```

```
TRF-Tools-238081a43f05d333b723bca9d3f5373c3c1c8a0a/trftools/_sound.py
TRF-Tools-238081a43f05d333b723bca9d3f5373c3c1c8a0a/trftools/__init__.py
TRF-Tools-238081a43f05d333b723bca9d3f5373c3c1c8a0a/trftools/neural/_edge_detector.py
TRF-Tools-238081a43f05d333b723bca9d3f5373c3c1c8a0a/trftools/pipeline/_eelfarm.py
derivatives/predictors/10~gammatone-1.pickle 1856376
derivatives/predictors/10~gammatone-8.pickle 14848843
derivatives/predictors/10~gammatone-on-1.pickle 1856582
derivatives/predictors/10~gammatone-on-8.pickle 14849049
derivatives/predictors/11b~gammatone-1.pickle 1644378
derivatives/predictors/11b~gammatone-8.pickle 13152845
derivatives/predictors/11b~gammatone-on-1.pickle 1644582
derivatives/predictors/11b~gammatone-on-8.pickle 13153049
derivatives/predictors/11~gammatone-1.pickle 2279576
derivatives/predictors/11~gammatone-8.pickle 18234443
derivatives/predictors/11~gammatone-on-1.pickle 2279782
derivatives/predictors/11~gammatone-on-8.pickle 18234649
derivatives/predictors/1~gammatone-1.pickle 1797174
derivatives/predictors/1~gammatone-8.pickle 14375241
derivatives/predictors/1~gammatone-on-1.pickle 1797382
derivatives/predictors/1~gammatone-on-8.pickle 14375449
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ext; grep -n "def gammatone_bank" -A75 TRF*/trftools/_sound.py; sed -n 95,300p e.py | grep -n "basis\|scale\|mean" ; grep -n "skip_failed=" e.py; sed -n 565,580p e.py
cat > ../t.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, trf
from scipy import ndimage
rng=np.random.default_rng(0)
# TFCE brute force, line
def brute(t):
    o=np.zeros_like(t)
    for l in range(1,int(t.max()/.1)+1):
        h=l*.1; lab,n=ndimage.label(t>=h)
        for k in range(1,n+1): o[lab==k]+=np.sqrt((lab==k).sum())*h*h
    return o
adj=trf.line_adjacency(100)
t=ndimage.gaussian_filter1d(rng.standard_normal(100),2)*8
e=np.empty(100);trf._tfce(t,adj.indptr.astype(np.int64),adj.indices.astype(np.int64),e,np.empty(100,np.int64),np.empty(100,np.int64))
print("tfce diff",abs(e-brute(t)).max(),e.max())
# false positive rates
p=[(lambda o:(o['min_p1'],o['min_p2']))(trf.map_test(ndimage.gaussian_filter1d(rng.standard_normal((18,100)),2,axis=1),adj,i,1000)) for i in range(400)]
print("FPR 1/2 tail",(np.array(p)<=.05).mean(0))
# solver recovery and null predictor
n=9000; imp=(rng.random((4,n))<.05)*rng.random((4,n))
y=np.stack([.8*np.roll(imp[0],10)+.5*np.roll(imp[1],30)+rng.standard_normal(n) for _ in range(20)])
D=trf.Design([imp],5);Y,_=D.place(np.eye(20,dtype=np.float32),[y.astype(np.float32)])
F=trf.Fit(D,Y,range(20))
for s in("l1","l2"):
    f=F.model([0,1,2,3],s,keep_h=[0,1])
    print(s,"lag peaks ms",(trf.basis(f['h']).mean(0).argmax(1)-10)*10,"gain real",(f['det_l1']-F.model([0,2,3],s)['det_l1']).mean(),"gain null",(f['det_l1']-F.model([0,1,2],s)['det_l1']).mean())
E
v/bin/python ../t.py
python3 - <<'E'
import math
a,sa,n=.50,.29,12
for m,s,l in((.19,.46,'stg sq stress'),(.14,.42,'stg+hg sq stress'),(-.03,.96,'stg l1n stress')):
    sp=math.sqrt((11*sa**2+17*s*s)/28); print(l,(a-m)/sp/math.sqrt(1/12+1/18),"crit 2.048")
E
```

```
22:def gammatone_bank(
23-        wav: NDVar,
24-        f_min: float,
25-        f_max: float,
26-        n: int,
27-        integration_window: float = 0.010,
28-        tstep: float = None,
29-        location: str = 'right',
30-        pad: bool = True,
31-        name: str = None,
32-) -> NDVar:
33-    """Gammatone filterbank response
34-
35-    Parameters
36-    ----------
37-    wav : NDVar
38-        Sound input.
39-    f_min : scalar
40-        Lower frequency cutoff.
41-    f_max : scalar
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/ext; grep -n "_get_h(\|h_with_nan\|skip_failed\|cross_predict\|_get_h_f" e.py; sed -n 405,432p e.py; sed -n 690,722p e.py; grep -n "scale\"\]\|'scale'\|h_scaled" *.py; grep -n '"scale"' $TMPDIR/s.txt $TMPDIR/c.txt | cut -c1-160
```

```
267:    def cross_predict(
424:    def h_with_nan(self):
557:    def _get_h(
559:            skip_failed: bool = False,
569:        if skip_failed:
572:                h = np.nanmean([split.h_with_nan() for split in split_results], 0)
579:    def _get_h_failed(self, i_test: int = None) -> np.ndarray:
648:            hs = [self._get_h(True, i) for i in i_tests]
655:            hs = [self._get_h(True)]
733:                    h_i, self._get_h_failed(i), 0,
746:            h, self._get_h_failed(), t_run,
            out[field.name] = new_values
        return cls(**out)


class SplitResult:
    __slots__ = ('split', 'h', 'h_failed')

    def __init__(self, split: Split, n_y: int, n_x: int, n_times_h: int):
        self.split = split
[... 56 more lines not kept]
```

**Agent**

## A. Outcomes

SW = `single_words.ipynb`, CS = `continuous_speech.ipynb`; numbers in brackets are cell indices. The claims file holds 30 claims. My outcomes are 16 reproduced, 6 partially reproduced, 6 not reproduced and 2 blocked.

| Claim | Outcome | Reason |
|---|---|---|
| behavior-probe-accuracy-all | blocked (data_missing) | Needs 23 scored participants. The archive holds sub-001 to sub-018 only, in both 1.1.0 and 1.0.0. |
| behavior-probe-accuracy-included | reproduced | Lowest 69.1%, mean 82.9% (SW [8]). |
| methods-full-model-performance | partially_reproduced | r = 0.249 is within tolerance. Explained variability is 3.70% (l1 norm) or 6.78% (squares), against a 2.61 to 3.19% range. The l1 fits already reach 3.21% inside the ROI, and a maximum over all sources cannot be lower (SW [20]). |
| methods-first-phoneme-not-separate | reproduced | One-tailed p = 0.999 (SW [22]). The split model is significantly *worse* (two-tailed p ≤ 0.0004), which the paper does not report. |
| fig3a-surprisal-improves-model | reproduced | p ≤ 0.0006 in all six readings and both tails (SW [24]). |
| fig3a-surprisal-in-stg | partially_reproduced | STG sources are significant in every reading. The map's peak lies in Heschl's gyrus in 3 of 6 readings, including the main one, and in precentral cortex in the other 3 (SW [27]). Borderline: the main reading alone gives "reproduced". |
| fig3a-entropy-no-improvement | reproduced | Deciding one-tailed test p = 0.22 (SW [29]). The closest reading (power scale, squares) gives p = 0.0502. |
| fig3-surprisal-greater-than-entropy | reproduced | Main p = 0.013 to 0.017 one-tailed, 0.028 to 0.034 two-tailed. Only power/squares two-tailed fails, p = 0.09 (SW [31]). |
| results-exclusions-do-not-matter | blocked (data_missing) | The three participants excluded for accuracy are not archived. |
| results-predictor-correlation-single-words | reproduced | r = 0.389 or 0.399, 4,889 phonemes (SW [13]). |
| results-predictor-correlation-continuous | not_reproduced | r = 0.476 or 0.474, against 0.41 ± 0.041 (CS [7]). |
| fig3b-effect-size-surprisal-single | reproduced | d = 1.67 (STG) or 1.62 (with Heschl's), l1 fits (SW [35]). |
| fig3b-effect-size-entropy-single | partially_reproduced | l1 fits give d = 0.58 to 0.65, outside 0.39 ± 0.039 but below 0.8. The stress-kept lexicon, fitted on l2 only, gives 0.41 and 0.38 (SW [37]). |
| fig3-roi-hemispheres-single | reproduced | Main p = 0.923 and 0.693. No reading is near 0.05 (SW [39]). |
| fig3-roi-hemispheres-continuous | reproduced | Main p = 0.112 and 0.413. Smallest p in any reading 0.078 (CS [21]). |
| fig3d-continuous-surprisal | reproduced | p = 0.0002 one-tailed (CS [13]). |
| fig3d-continuous-entropy | reproduced | p = 0.0002 one-tailed (CS [15]). |
| fig3-continuous-surprisal-entropy-equal | not_reproduced | Two-tailed p = 0.027 (l1 norm) and 0.022 (squares). The 0.6 power scale gives 0.0503 and 0.0532, so the outcome depends on D4 (CS [17]). |
| fig3c-effect-sizes-continuous | reproduced | d = 2.03 and 1.86, both within tolerance (STG, l1 norm, l1 fits; CS [23]). |
| fig3b-ratio-single-words | not_reproduced | l1 fits give M = 0.31 to 0.38, outside 0.10 ± 0.14. The SD of 0.58 matches (SW [41]). Some l2 variants bring the mean into range, but none brings both. |
| fig3bc-ratio-higher-continuous | not_reproduced | t(28) = 0.61 to 1.13, p ≥ 0.27. Continuous M = 0.51, against 0.68 ± 0.13 (CS [25]). |
| fig4-effect-sizes-matched | partially_reproduced | l1 fits: surprisal d = 1.36 is within tolerance, entropy 1.64 is not. Both are below the full-data values of 2.03 and 1.86 (CS [27]). |
| fig4-ratio-higher-matched | reproduced | M = 1.15, t(28) = 2.89, p = 0.007. All four D5/D7 readings hold (CS [29]). |
| results-syllables-surprisal-greater | partially_reproduced | Multisyllabic p ≤ 0.005. Monosyllabic p = 0.17 to 0.32 (SW [43]). |
| fig5a-two-peaks | reproduced | Hemisphere average peaks at 90 and 360 ms (SW [47]). The right hemisphere's own early peak is at 150 ms. |
| fig5b-peaks-in-stg | not_reproduced | 0 of 4 maxima in STG or Heschl's gyrus with ±50 ms windows, 1 of 4 with half-height windows (SW [49]). |
| fig5c-current-directions | reproduced | Positive at 90 ms and negative at 360 ms in both hemispheres and both D8 readings (SW [51]). The right early value is small (+0.0037) and is already negative at that hemisphere's own 150 ms peak. |
| fig5c-early-peak-not-significant-right | reproduced | Smallest p = 0.069 to 0.074. Left p = 0.0006 (SW [53]). |
| fig5c-no-hemisphere-difference | not_reproduced | p = 0.026 to 0.031 at 110 ms, significant from 100 to 120 ms in all five seeds (SW [55]). |
| fig5d-dipole-auditory-cortex | partially_reproduced | Right maximum in Heschl's gyrus. Left maximum in supramarginal, 11 mm away, with the STG/Heschl maximum at 99% of it (SW [57]). |

**Blocked claims, checked through the OpenNeuro API.** Both snapshots contain 18 participants plus the empty room, and `participants.tsv` lists the same 18. No part of either claim can be tested.

**Chance level.** The paper states none for a selection, so there is nothing to compare.

## B. Problems

1. **[affects a conclusion] Lexicon reading D3(b), stress kept, was never run with the paper's l1 error** (`fit_words`, `fit_audiobook`; SW [37], [41]).
   - With l2, this reading moves entropy d into tolerance (0.41, 0.38).
   - It also moves the mean ratio to between −0.08 and 0.19.
   - It could change fig3b-effect-size-entropy-single and fig3b-ratio-single-words.

2. **[affects a conclusion] The ratio comparison was run only for the main D3/D4 reading** (`compare`, CS [25], [29]).
   - Neither the stress-kept nor the power-scale t test between experiments is shown, though the l2 fits exist.
   - I combined the stress-kept, squares single-word ratios (0.19 ± 0.46 and 0.14 ± 0.42) with the main-reading continuous ratio (about 0.50 ± 0.29). This gives t(28) of about 2.1 and 2.6, above the critical 2.05.
   - This is only indicative, because the stress-kept continuous ratio is not printed. "Not reproduced" for fig3bc-ratio-higher-continuous is therefore not shown to be robust.

3. **[affects a conclusion] All maps, the syllable models and the TRFs use squared error instead of the paper's l1** (`boost_l2`; SW [22] to [31], [43] to [57]; CS [13] to [17]).
   - The deviation is stated, but it is not neutral. ROI surprisal d falls from 1.67 to 1.44, and per-participant TRF correlations between solvers are 0.79 to 0.95.
   - Results near threshold rest on it: fig3-continuous-surprisal-entropy-equal (0.027), fig5c-no-hemisphere-difference (0.026) and fig5c-early-peak-not-significant-right (0.07). So do the fig5b and fig5d locations.
   - The syllable models are restricted to the ROI, where l1 was feasible, yet were not fitted with it.

4. **[affects a conclusion] D4 decides fig3-continuous-surprisal-entropy-equal** (CS [17]). The main (linear) scale gives p = 0.027 and the 0.6 power scale gives 0.0503. By the claims file, the power scale is the one eLife 2022 used for this audiobook. A conclusion must report the conflict.

5. **[affects a conclusion] Timing of segments 6 and 7 for listeners 04, 05 and 06** (CS [4], [5]).
   - The trigger interval is about 1.26 s longer than the alignment, and the cause is unresolved.
   - The notebook relies on "a check not run here", covering only listeners 04 and 06. That evidence cannot be verified.
   - Segment 6 is about half of the matched data, so 3 of 12 listeners may be partly misaligned in both fig4 claims. Listener 04 also has the most extreme matched ratio (3.45).

6. **[affects a conclusion] TRF scale for Figure 5B to 5D is not treated as open** (`fit_words`, SW [45] to [57]).
   - TRFs are kept in per-source normalized units. The Figure 5 legend states this scale for panel A only, while panel B is described as "estimated currents".
   - The per-source divisor is saved (`["scale"]`) but never used. Rescaling could move the maxima that decide fig5b and fig5d, and change PC1.

7. **[does not affect a conclusion] Edge-detector saturation** (`edge_detector`, `word_acoustics`). C = 30 comes from a paper that applies it to 0.6-power spectrograms. Here it is also applied to untransformed int16-scale amplitudes, where it may saturate strongly. The claims file names C = 0 as a variant, and it was not run. I expect little effect because the power reading mostly agrees, but this is untested.

8. **[does not affect a conclusion] ICA selection is an automatic rule** (`artifact_components`), a stated and reasonable assumption. The no-ICA variant is shown for the ROI only, not for the maps or TRFs. Participant 012 has no component meeting the regularity criterion, and Picard did not converge once.

9. **[does not affect a conclusion] Empty-room noise is not processed like the data** (`_sensor`, `operator`). The docstring says it is, but the noise skips temporal signal space separation.

10. **[does not affect a conclusion] Depth weighting of 0.8** (`operator`) is the software default, not from the paper, and is stated only in a docstring. It can shift source maxima and belongs among the notebook's assumptions.

11. **[does not affect a conclusion] The participant with 13 of 97 correct is not identifiable** (SW [9], [10]). No score is 13 or 84. The notebook says so, but the identity of the archived 18 with the paper's 18 rests on the matching minimum and mean.

**Checks that passed**
- **Boosting:** by reading, the loop is equivalent to Eelbrain 0.34 at the cited commit, including the undo step, the final reversal and the handling of failed fits. I did not run Eelbrain itself.
- **Synthetic tests:** both solvers recover planted lags of 100 and 300 ms, and a null predictor gives a slightly negative gain.
- **TFCE:** it matches a brute-force version. False-positive rates over 400 null simulations were 5.0% one-tailed and 7.5% two-tailed. The second is somewhat high, about 2 standard errors above 5%.
- **Edge detector:** it matches TRF-Tools.
- **Leakage:** test partitions are not used in training or validation. Only centring and scaling use all data, as I understand Eelbrain also does.
- **Claims file:** all 30 quotes occur in the paper, and I found no misreading that changes a test.

## C. Could not check

- **D3(b) and D4(b) under l1.** Needed: ROI effect sizes and ratios for "stress" and "power" fitted on l1, in both datasets.
- **Ratio t tests for the other readings.** Needed: `compare` output for "stress" and "power", at least with l2.
- **Whether l2 drives the map results.** Needed: l1 maps for the continuous surprisal-minus-entropy test, and l1 TRFs over the whole Figure 5 region.
- **Syllable models under l1.** Needed: SW [43] repeated with the l1 solver.
- **Segment 6 and 7 alignment.** Needed: the lag or shift check for listeners 04, 05 and 06, and the matched analysis without them.
- **Figure 5 in source units.** Needed: the SW [49] and [57] maxima after multiplying TRFs by the stored scale.
- **Why the audiobook correlation is 0.476.** Needed: the COCA-prior variant that the claims file mentions, and a list of the words missing from SUBTLEX.
- **ICA choices.** Needed: topographies and time courses of the removed components.
- **Figures.** I judged from printed output only and did not inspect the map images.

## End of run

23 turns, 3 minutes, $1.76 at API prices, result: success.
