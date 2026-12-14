# chehade-2026 · author-revise-1 · run 49048008850

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/chehade-2026/verifier-1-report.md; ls entries/chehade-2026 entries/chehade-2026/*;
```

```
Sun Dec 13 01:05:07 UTC 2026
**A. Outcomes, one row per claim (32 claims in the claims file)**

| Claim | Outcome | Reason |
|---|---|---|
| fig1-14wk-similar | blocked (data_missing) | Neither the DANDI files nor the Zenodo versions hold every reach with its outcome (cells 9, 10, 20). The CSp cohort's total reach counts could be tested; the notebook prints their means (cell 20) but fits no model. |
| fig1-reaching-declines | blocked (data_missing) | Same as above. The success rate cannot be tested. The reach-count half could be tested on the CSp cohort only, with 3 MitoPark mice at 20 weeks. |
| fig2jk-rusboost-decodes-reaches | reproduced | Real F1 beats shuffled F1 in all 8 contrasts (BH p about 0) under both shuffles, and in the CSp-only check (cell 22). MitoPark F1 is 0.20 to 0.31, below the paper's 0.38 to 0.45; the criterion does not test this. |
| fig2m-reach-epoch-duration | reproduced | Mean duration: BH p 0.107, 1e-4, <1e-5, <1e-5. The MitoPark/control ratio falls from 0.51 to 0.13. Total duration and the CSp-only check agree (cell 24). |
| fig2n-nonreach-event-frequency | not_reproduced | At the main MAD 3 cut-off, the noise-SD events give a group effect p = 0.091. The trace-SD events give p = 0.0007, but the reductions (9.4, 9.5, 6.4, 15.9%) are all outside tolerance (cell 27). Only the trace-SD, MAD 2.5 variant would be partial (2 of 4). The model-estimated percentage reading was never run. |
| fig2o-reach-event-frequency | not_reproduced | Noise-SD: group p = 0.15. Trace-SD: p = 3e-11, but at every cut-off only the 14-week reduction is in tolerance; 18 weeks gives 53 to 61% against 20% (cell 28). |
| supp2bc-event-auc-unchanged | reproduced (trace-SD only) | Trace-SD: 0 significant contrasts in both epoch types. Noise-SD: 20 weeks non-reach BH p = 0.029 and 18 weeks reach p = 0.011, both borderline under Wald z (cell 29). |
| fig3cg-nonreach-subtypes-unchanged | reproduced | 0 of 8 contrasts significant under all 6 SD × MAD variants (cell 30). |
| fig
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l docs/protocol.md; grep -n "^#" docs/protocol.md
```

```
819 docs/protocol.md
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
[... 2 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 199,
 "limit": 620
}
```

```
199	## Author
200	
201	The workflow puts the paper under `paper/`, as for the reader. Read it to
202	understand the claims, their data and their figures. The claims file still
203	decides what is tested: do not change a claim's statement, expected values or
204	criterion. A method detail the claims file lacks is taken from the paper
205	(step 6).
206	
207	**Time.** An author run is stopped five hours after it starts, and whatever
208	is not recorded by then is lost. The prompt says when the run started and the
209	time by which to finish. Check the clock (`date -u`) between steps. When that
210	time comes, stop analysing and finish: record each claim not yet tested as
211	blocked, `too_large` where the computation is what stopped it, saying how far
212	it got, then write the attempt record and run the entry's checks. A record
213	with some claims blocked for time is worth more than a run that is cut off.
214	
215	### 1. Establish what can be tested
216	
217	Do this before any analysis.
218	
[... 600 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts/ | grep chehade; wc -l attempts/chehade-2026-01.yaml entries/chehade-2026/* claims/chehade-2026.yaml 2>/dev/null; ls claims | grep chehade; ls questions | grep chehade; ls executed/chehade-2026/ 2>/dev/null; ls paper/; which R Rscript; python -c "import pymer4" 2>&1 | tail -1
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "attempts/chehade-2026-01.yaml"
}
```

```
1	schema_version: 3
2	id: chehade-2026-01
3	datasets:
4	- archive: dandi
5	  id: "002042"
6	  version: 0.261028.2212
7	  doi: 10.48324/dandi.002042/0.261028.2212
8	  relation: primary
9	paper: doi:10.64898/2026.05.29.728524
10	date: 2026-12-12
11	entry: chehade-2026
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 470 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/chehade-2026/chehade.py"
}
```

```
1	"""Loading and measures for the attempt on Chehade et al. (2026), DANDI:002042.
2	
3	Data sources
4	------------
5	DANDI:002042, version ``DANDI_VERSION``, holds the raw one-photon videos
6	(OnePhotonSeries) of the sessions, with subject metadata. It holds no cell
7	traces, cell labels or reach times. These are in the paper's own Zenodo
8	deposit, record ``ZENODO_RECORD`` (the version the paper's Key Resource Table
9	cites), which this module streams: CNMF-E raw traces (one csv per mouse and
10	age), cell lists with green and red channel status, reach-peak timestamps and
11	the mouse table.
12	
13	Where each parameter comes from is said where it is defined:
14	"claims" is the claims file's criterion or opening comment (which cite the
15	paper or its code), "paper" a passage of the paper (Methods), "assumption" a
16	choice the paper leaves open, "standard" a detail that cannot change a result.
17	"""
18	
19	import io
20	import re
[... 703 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/chehade-2026 && python - <<'EOF'
import json
nb=json.load(open('reproduce_chehade_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    src=''.join(c['source'])
    print(f"=== cell {i} [{c['cell_type']}] tags={c.get('metadata',{}).get('tags')} lines={src.count(chr(10))+1}")
    print(src[:300])
EOF
```

```
=== cell 0 [markdown] tags=None lines=27
# Reproducing Chehade et al. (2026) on DANDI:002042 and the paper's Zenodo deposit

Paper: Chehade, Berezhnoi, Somavarapu, Wang, Jiang, Chen, Risk, Wichmann and Chu (2026), "Emergence of Task-Related Motor Cortical Dysfunction in Mice with Progressive Parkinsonism", bioRxiv preprint, doi:10.64898/20
=== cell 1 [code] tags=None lines=24
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[v] = "1"  # many small fits in 4 worker processes
import io, time, zlib, resource, warnings
import numpy as np
import pandas as pd
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

=== cell 2 [markdown] tags=None lines=1
## Sources: the files read and their checksums
=== cell 3 [code] tags=None lines=9
import requests
for rec in (C.ZENODO_RECORD, C.ZENODO_LATEST):
    r = requests.get(f"https://zenodo.org/api/records/{rec}", timeout=60).json()
    print(rec, r["metadata"]["title"], r["metadata"]["publication_date"])
[... 411 more lines not kept]
```

**Agent calls Bash**

```bash
cd  && python - <<'EOF'
import json
nb=json.load(open('executed/chehade-2026/reproduce_chehade_2026.ipynb'))
for i in [13,14,16,78]:
    c=nb['cells'][i]
    print("=== cell",i)
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print(''.join(o.get('text','')) if 'text' in o else o.get('data',{}).get('text/plain',''))
EOF
cat executed/chehade-2026/result.json | head -50
```

```
=== cell 13
def reach_source(k):
    if k in reach_v1 and k not in same:
        return np.sort(reach_v1[k]), "all (20213678)"
    if k in reach_new:
        return np.sort(reach_new[k].t.to_numpy()), "subset (24798336)"
    return None, "none"

sessions, results, futures = {}, {}, {}
t_load = time.time()
with ProcessPoolExecutor(4) as pool:
    for age, mouse, t, names, status, tr in C.iter_traces():
        k = (age, mouse)
        good = ~np.isnan(tr).any(1)
        acc = status == "accepted"
        cl = cell_lists.get(k)
        red = None
        if cl is not None and list(cl.Name.str.strip()) == names:
            red = cl.Red.to_numpy()[acc]
        reach, src = reach_source(k)
[... 114 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,140p claims/chehade-2026.yaml
```

```
# Claims for Chehade, Berezhnoi, Somavarapu, Wang, Jiang, Chen, Risk, Wichmann & Chu (2026),
# "Emergence of Task-Related Motor Cortical Dysfunction in Mice with Progressive Parkinsonism",
# bioRxiv preprint, doi:10.64898/2026.05.29.728524, tested on DANDI:002042.
#
# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-12, protocol pilot-20 (docs/protocol.md, Reader).
#
# Text read: the bioRxiv preprint, version 1, as served by PubMed Central (PMC13252005, flattened
# JATS, paper/10.64898-2026.05.29.728524.txt): main text, Material and Methods, figure legends.
# Supplement 1 (Key Resource Table, xlsx) and Supplement 2 (Supplementary Figure legends 1 to 7,
# docx) are in the same text file. No PDF was supplied; the figures themselves were not seen, so
# what a panel shows is taken from the text, the legends and the Source Data Table.
#
# The legends point to a "Source Data Table" for "Detailed numbers and statistics". It and the
# code are in the paper's Zenodo deposit. The Key Resource Table cites doi:10.5281/zenodo.20213678
# (published 2026); the Data and code availability statement cites doi:10.5281/zenodo.18295485,
# which now resolves to a later version (doi:10.5281/zenodo.24798336, 2026-12-03) made for a
# revised manuscript with another title. Version 20213678, the one contemporary with this text,
# was read. From it were read Readme.docx, "MATLAB codes.zip" (rusboost.m,
# cohen_kappa_within_group.mlx, spectral_clustering_allages.mlx,
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
cd claims && python - <<'EOF'
import yaml
c=yaml.safe_load(open('chehade-2026.yaml'))
for cl in c['claims']:
    if cl['id'] in ('fig1-14wk-similar','fig1-reaching-declines','fig2n-nonreach-event-frequency','fig2o-reach-event-frequency','fig3d-csp-reach-frequency-declines','supp2bc-event-auc-unchanged','fig6-seven-functional-clusters','fig6fi-cluster-proportions','fig7a-reach-decoding-accurate','fig7a-accuracy-no-group-difference','fig7c-cluster-weights-diverge','supp3-pairwise-correlation-unchanged','supp1i-striatal-th-loss','fig4g-up-variability','fig4f-down-modulation-magnitude'):
        print(yaml.safe_dump(cl, width=110, sort_keys=False)); print('-----')
EOF
```

```
id: fig1-14wk-similar
statement: At 14 weeks of age MitoPark mice performed the single-pellet reaching task as well as littermate controls,
  in both total number of reaches and success rate.
source: Results, Skilled movement deteriorates during progressive loss of midbrain DA neurons, paragraph 1; Figure
  1B-C
quote: Once recovered from surgery, MitoPark mice showed performance similar to that of littermate controls on the
  task at 14 weeks of age
criterion: A claim of absence, judged on the paper's test (Methods, Behavior training and data analysis; linear_mixed_models.qmd,
  Figure 1B and 1C). Per mouse and age, the total number of reaches and the success rate (successful reaches over
  all reaches, in percent) from the session's annotations. For each measure a linear mixed model y ~ group * age
  + (1 | mouse), age a factor of four levels; group contrasts within each age by emmeans with Kenward-Roger df;
  Benjamini-Hochberg across the four ages. Reproduced when the 14-week contrast is not significant (adjusted p >=
  0.05) for both measures, not reproduced when it is for either. The Source Data Table gives adjusted p = 0.57 (reaches)
  and 0.45 (success rate). Group means and the effect sizes are reported either way.

-----
id: fig1-reaching-declines
statement: From 16 weeks on, MitoPark mice performed the reaching task worse than littermate controls and the impairment
  worsened with age; both the total number of reaches and the success rate decreased.
source: Figure 1B-C; Results, Skilled movement deteriorates during progressive loss of midbrain DA neurons, paragraph
[... 350 more lines not kept]
```

**Agent calls Bash**

```bash
cd  && grep -n -i -E "standard deviation|median method|peri-event|isolated|Pearson|qgam|gamm|nVue" paper/10.64898-2026.05.29.728524.txt | head -60; python -c "
import sys; sys.path.insert(0,'entries/chehade-2026'); import chehade as C
m=C.load_mice(); print(m.columns.tolist()); print(m.head(30).to_string())"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  && grep -o -i -E ".{300}(2 standard deviations|nVue 1|median method).{400}" paper/10.64898-2026.05.29.728524.txt; cd entries/chehade-2026 && python -c "
import chehade as C
m=C.load_mice(); print(m.columns.tolist()); print(m.to_string())"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  && grep -o -i -E "Events were then extracted.{700}" paper/10.64898-2026.05.29.728524.txt; grep -o -E " 60 [A-Z][^.]{0,300}\." paper/10.64898-2026.05.29.728524.txt | head; ls .venv* venv* 2>/dev/null | head; ls ~/.cache 2>/dev/null; python tools/entry.py --help 2>&1 | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat entries/chehade-2026/requirements.in entries/chehade-2026/entry.yaml; which uv; grep -n "venv\|uv " tools/entry.py | head -20; echo $TMPDIR
```

```
fsspec
aiohttp
requests
remfile
h5py
numpy
pandas
scipy
statsmodels
scikit-learn
openpyxl
schema_version: 1
name: chehade-2026
type: reproduction
title: Motor cortical activity in progressive Parkinsonism (Chehade et al. 2026)
description: Tests the findings of Chehade et al. (2026) on M1 calcium imaging of MitoPark mice and
  littermate controls during a reaching task. DANDI:002042 holds only the raw one-photon videos, so
  the analysis runs on the CNMF-E traces, cell labels and reach times of the paper's Zenodo deposit,
  linked to the DANDI sessions by subject, age and frame count. It tests event frequency and AUC,
  reach decoding, peri-event modulation, functional clusters and logistic-regression decoding; the
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
ls executed/chehade-2026/.venv/bin/python && executed/chehade-2026/.venv/bin/python -c "import statsmodels, sklearn, scipy, numpy; print(statsmodels.__version__, numpy.__version__, scipy.__version__)"; date -u
```

```
executed/chehade-2026/.venv/bin/python
0.15.0 2.5.5 1.18.1
Sun Dec 13 01:06:52 UTC 2026
```

**Agent calls ToolSearch**

```json
{
 "query": "select:WebSearch,WebFetch",
 "max_results": 2
}
```

Result: no output.

**Agent calls Bash**

```bash
curl -s "https://api.github.com/search/repositories?q=ideas-toolbox+inscopix" | python -c "import json,sys; d=json.load(sys.stdin); [print(r['full_name'], r['html_url'], r['description']) for r in d.get('items',[])]" ; curl -s "https://api.github.com/orgs/inscopix/repos?per_page=100" | python -c "import json,sys; d=json.load(sys.stdin); [print(r['full_name']) for r in d] if isinstance(d,list) else print(d)"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
for r in ideas-neural-circuit-analysis ideas-toolbox-caiman; do echo "== $r"; curl -s "https://api.github.com/repos/inscopix/$r" | python -c "import json,sys; d=json.load(sys.stdin); print(d['default_branch'], d['pushed_at'], d['description'])"; curl -s "https://api.github.com/repos/inscopix/$r/git/trees/HEAD?recursive=1" | python -c "import json,sys; d=json.load(sys.stdin); [print(t['path']) for t in d['tree'] if t['path'].endswith('.py') or t['path'].endswith('.json')]" | grep -v -i test | head -80; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && rm -rf inca && git clone -q --depth 50 https://github.com/inscopix/ideas-neural-circuit-analysis inca && cd inca && git log --format="%H %ad %s" | tail -3; git log -1 --format=%H; grep -n -i "shuffle\|def \|null\|percentile\|quantile\|significan" analysis/peri_event_workflow.py | head -80
```

```
5ce24ede09afe0317648b463c295fceedb7c5f0d Mon Sep 29 15:59:31 2025 +0200 updating specs and Makefile
29edcef1b9c35d9dfd8b74c9d0e19caa2cd2476f Fri Sep 26 17:33:27 2025 +0200 image_spec to schema
37bebdcecec47fe32d6679145ef2f35d75156c82 Thu Sep 18 11:23:07 2025 -0700 Initial commit
7bb9d811a29867f46e31e2b742b4c9659f395119
35:def nanmean_iterative(event_windows, cell_indices):
70:def extract_event_windows(traces, event_indices, time_window):
109:def extract_mean_event_windows_per_event_shuffle(
110:    traces, event_indices_shuffles, time_window
112:    """Given shuffled event times, splice out window around each event,
113:    and compute mean event window per shuffle.
116:    :param event_indices_shuffles: shuffles of event indices <2d array (num_shuffles, num_events)>
120:    :return event_windows: mean event window for each shuffle
121:                           - <array(num_shuffles, num_timepoints)> for single input trace
122:                           - <array(num_shuffles, num_timepoints_per_window, num_cells)> for
127:    num_shuffles = len(event_indices_shuffles)
131:            (num_shuffles, num_timepoints_per_window), dtype="float32"
136:            (num_shuffles, num_timepoints_per_window, num_cells),
144:    for i in range(num_shuffles):
145:        # extract event windows for the current shuffle
146:        shuffle_event_windows = extract_event_windows(
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/inca && sed -n 60,110p analysis/peri_event_workflow.py; sed -n 155,186p analysis/peri_event_workflow.py; sed -n 323,376p analysis/peri_event_workflow.py; grep -n "shuffle\|pre_event_indices\|post_event_indices\|statistical_window\|random\|rng\|seed" analysis/peri_event_workflow.py | sed -n 1,200p | grep -v "^1[0-9][0-9]:\|^2[0-2][0-9]:"
```

```
nan_indices = np.isnan(data)
        data[nan_indices] = avg[nan_indices]

        # update average
        avg *= n / (n + 1)
        avg += data / (n + 1)

    return avg.astype("float32")


def extract_event_windows(traces, event_indices, time_window):
    """Splice out traces around each event.
    - The length of the trace is defined by the time window.

    :param traces: input traces <1d array for single trace, or 2d array for multiple traces>
    :param event_indices: indices of the individual events <1d array>
    :param time_window: number of frames to consider before (pre) and after (post)
                        each event <tuple (pre,post)>

    :return event_windows: window of time around each event
[... 281 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/inca && sed -n 2100,2240p analysis/peri_event_workflow.py; cat .ideas/peri_event_workflow/inputs.json | head -60
```

```
# compute start index of each item in the series
        series_start_indices = [0]
        for f in input_cellset_files[:-1]:
            cs = isx.CellSet.read(f)
            series_start_indices.append(
                series_start_indices[-1] + cs.timing.num_samples
            )

        # - loop over items in the series, each time considering whether events exceed the
        #   temporal boundaries of the item
        series_item_indices = series_start_indices + [max_time_index]

        # - Compute the indices of the beginning and end of each item in the series
        #   assuming a continuous timeline across the series.
        series_item_endpoints = []
        for row_start_index, row_end_index in zip(
            series_item_indices, series_item_indices[1:]
        ):
            # retrieve start and end times of this portion of the series
            subset_traces_start_time = traces_timepoints[row_start_index]
[... 143 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/inca && grep -rn -i "def .*event\|find_peaks\|deconv\|median_filter\|sliding" --include=*.py . | grep -v test | head -20; cd  grep -o -E "References.{0,100}" paper/*.txt | head -2; python - <<'EOF'
t=open('paper/10.64898-2026.05.29.728524.txt').read()
i=t.find('59 ',t.rfind('References') if 'References' in t else 0)
import re
for m in re.finditer(r'Romano|Pnevmatikakis|Giovannucci|Friedrich', t): print(t[max(0,m.start()-200):m.start()+200].replace('\n',' ')); print('---')
EOF
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && rm -rf itc && git clone -q --depth 1 https://github.com/inscopix/ideas-toolbox-caiman itc && cd itc && git log -1 --format="%H %ad"; grep -n -i "noise_method\|noise_range\|GetSn\|constrained_foopsi\|deconvolve" toolbox/tools/caiman_isx_academic.py | head -20; cat inputs/caiman_isx_academic__spike_extraction.json
```

```
3d75bfdf16b69727e8b193e33d2d788713c18fa9 Thu Dec 10 06:42:04 2026 -0800
19:from caiman.source_extraction.cnmf.deconvolution import constrained_foopsi
1173:    noise_method: str = "logmexp",
1174:    noise_range: str = "0.25,0.5",
1194:    :param noise_method: Power spectrum averaging method used for noise estimation
1195:    :param noise_range: Range of normalized frequencies over which to compute the power spectrum for noise estimation. The range should be specified as 'fmin,fmax', where fmin and fmax refer to the minimum and maximum of the normalized frequency range to use (e.g.: 0.25,0.5).
1221:    if isinstance(noise_range, list):
1222:        noise_range = ",".join(noise_range)
1232:    noise_range = [float(n) for n in noise_range.split(",")]
1276:        # deconvolve calcium traces and extract neural spikes
1284:            denoised_trace, _, _, _, _, spikes, _ = constrained_foopsi(
1293:                noise_range=noise_range,
1294:                noise_method=noise_method,
{
    "input_cellset_files": ["/ideas/data/cellset_series_part1.isxd"],
    "p": 1,
    "method_deconvolution": "oasis",
    "bas_nonneg": true,
    "noise_method": "logmexp",
    "noise_range": "0.25,0.5",
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/chehade-2026 && python - <<'EOF'
import json
nb=json.load(open('reproduce_chehade_2026.ipynb'))
for i in [1,23,26,29,30,32,34,36,38,42,45,47,51,55,59,62,64,66,69,71,73,75]:
    print(f"=== cell {i}"); print(''.join(nb['cells'][i]['source']))
EOF
```

```
=== cell 1
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[v] = "1"  # many small fits in 4 worker processes
import io, time, zlib, resource, warnings
import numpy as np
import pandas as pd
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from scipy import stats
import chehade as C

warnings.filterwarnings("ignore")
pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
T0 = time.time()

def seed(claim):
    return zlib.crc32(f"chehade-2026/{claim}".encode())

SEEDS = dict(peri=seed("fig4d-fewer-modulated-pyramidal"),
[... 405 more lines not kept]
```

**Agent calls Bash**

```bash
date -u
```

```
Sun Dec 13 01:08:22 UTC 2026
```

**Agent calls Bash**

```bash
python - <<'EOF'
src = open('chehade.py').read()
a = src.index('def lmm(df, y, fixed, groups="mouse", nested=True):')
b = src.index('def age_contrasts(')
new = '''class LMM:
    """Linear mixed model y ~ fixed + (1 | mouse) [+ (1 | mouse:age)], fitted by REML, with
    Satterthwaite degrees of freedom for contrasts (as lmerTest). The paper's emmeans contrasts
    use Kenward-Roger df (claims, opening comment), which needs R pbkrtest; Satterthwaite is the
    closest that can be computed here (deviation). A variance component estimated at zero is a
    boundary (singular) fit, as in lme4; it is kept in the model and listed in ``SINGULAR``.

    The REML criterion is profiled over the residual variance and computed from per-mouse
    sums (X'X, Z'X, Z'Z, ...), with Z the mouse intercept and, when nested, one column per age
    of the mouse. Variance parameters are optimised as square roots of their ratio to the
    residual variance (L-BFGS-B)."""

    def __init__(self, df, y, fixed, groups="mouse", nested=True):
        import patsy
        from scipy import optimize
        df = df.reset_index(drop=True)
        Y, X = patsy.dmatrices(f"{y} ~ {fixed}", df, return_type="dataframe")
        self.names = list(X.columns)
        Xa, ya = X.to_numpy(float), Y.to_numpy(float)[:, 0]
        g = df.loc[Y.index, groups].to_numpy()
        ages = df.loc[Y.index, "age"].to_numpy() if nested else None
        self.nested, self.N, self.p = nested, len(ya), Xa.shape[1]
        self.blocks = []
        for m in pd.unique(g):
            i = g == m
            Xi, yi = Xa[i], ya[i]
            cols = [np.ones(i.sum())]
            if nested:
                cols += [(ages[i] == a).astype(float) for a in np.unique(ages[i])]
            Z = np.column_stack(cols)
            kind = np.array([0] + [1] * (Z.shape[1] - 1))
            self.blocks.append(dict(ZtZ=Z.T @ Z, ZtX=Z.T @ Xi, Zty=Z.T @ yi, XtX=Xi.T @ Xi,
                                    Xty=Xi.T @ yi, yty=yi @ yi, kind=kind))
        self.n_vc = 2 if nested else 1
        best = None
        for start in ([0.5] * self.n_vc, [1.5] * self.n_vc, [0.05] * self.n_vc):
            r = optimize.minimize(self._profiled, np.array(start), method="L-BFGS-B",
                                  bounds=[(0, None)] * self.n_vc)
            if best is None or r.fun < best.fun:
                best = r
        t = best.x
        XVX, XVy, yVy, _ = self._sums(t ** 2)
        beta = np.linalg.solve(XVX, XVy)
        s2 = (yVy - beta @ XVy) / (self.N - self.p)
        self.sigma2 = s2
        self.vc = s2 * t ** 2  # mouse, mouse:age
        self.fe_params = pd.Series(beta, index=self.names)
        self._cov = s2 * np.linalg.inv(XVX)
        self.singular = bool((self.vc < 1e-8 * s2).any())
        if self.singular:
            SINGULAR.append(f"{y} ~ {fixed}" + (" + (1|mouse/age)" if nested else " + (1|mouse)"))
        # variance parameters kept for the Satterthwaite df: those not on the boundary
        self._phi_idx = [j for j in range(self.n_vc) if self.vc[j] >= 1e-8 * s2]
        phi = np.r_[self.vc[self._phi_idx], s2]
        H = self._hessian(phi)
        try:
            self._A = 2 * np.linalg.inv(H)  # asymptotic covariance of the variance parameters
        except np.linalg.LinAlgError:
            self._A = 2 * np.linalg.pinv(H)
        self._phi = phi
        self.converged = bool(best.success)

    def _sums(self, rel):
        """X'V*^-1 X, X'V*^-1 y, y'V*^-1 y and log|V*| for V* = I + Z G* Z', G* = diag(rel by kind)."""
        p = self.p
        XVX, XVy, yVy, logdet = np.zeros((p, p)), np.zeros(p), 0.0, 0.0
        for b in self.blocks:
            G = rel[b["kind"]] if self.nested else np.full(len(b["kind"]), rel[0])
            Aq = np.eye(len(G)) + b["ZtZ"] * G[None, :]
            sign, ld = np.linalg.slogdet(Aq)
            logdet += ld
            GZtX = G[:, None] * b["ZtX"]
            GZty = G * b["Zty"]
            S_X = np.linalg.solve(Aq, GZtX)
            S_y = np.linalg.solve(Aq, GZty)
            XVX += b["XtX"] - b["ZtX"].T @ S_X
            XVy += b["Xty"] - b["ZtX"].T @ S_y
            yVy += b["yty"] - b["Zty"] @ S_y
        return XVX, XVy, yVy, logdet

    def _profiled(self, t):
        XVX, XVy, yVy, logdet = self._sums(np.asarray(t) ** 2)
        beta = np.linalg.solve(XVX, XVy)
        r2 = max(yVy - beta @ XVy, 1e-300)
        return (self.N - self.p) * np.log(r2) + logdet + np.linalg.slogdet(XVX)[1]

    def _rel(self, phi):
        rel = np.zeros(self.n_vc)
        rel[self._phi_idx] = phi[:-1] / phi[-1]
        return rel

    def _deviance(self, phi):
        """-2 REML log-likelihood (without constants) at absolute variances phi."""
        s2 = phi[-1]
        XVX, XVy, yVy, logdet = self._sums(self._rel(phi))
        beta = np.linalg.solve(XVX, XVy)
        return (self.N * np.log(s2) + logdet + np.linalg.slogdet(XVX / s2)[1]
                + (yVy - beta @ XVy) / s2)

    def _cov_at(self, phi):
        XVX = self._sums(self._rel(phi))[0]
        return phi[-1] * np.linalg.inv(XVX)

    def _hessian(self, phi):
        k = len(phi)
        h = 1e-3 * phi
        H = np.zeros((k, k))
        for i in range(k):
            for j in range(i, k):
                ei, ej = np.eye(k)[i] * h[i], np.eye(k)[j] * h[j]
                f = lambda d: self._deviance(phi + d)
                H[i, j] = H[j, i] = (f(ei + ej) - f(ei - ej) - f(-ei + ej) + f(-ei - ej)) / (4 * h[i] * h[j])
        return H / 2  # Hessian of -l_R

    def _grad_cov(self, L):
        """Gradient of L' Cov(beta) L with respect to the variance parameters."""
        k = len(self._phi)
        h = 1e-4 * self._phi
        return np.array([(L @ self._cov_at(self._phi + np.eye(k)[i] * h[i]) @ L
                          - L @ self._cov_at(self._phi - np.eye(k)[i] * h[i]) @ L) / (2 * h[i])
                         for i in range(k)])

    def cov_params(self):
        return pd.DataFrame(self._cov, index=self.names, columns=self.names)

    def df(self, L):
        """Satterthwaite df of the contrast L'beta."""
        v = L @ self._cov @ L
        g = self._grad_cov(L)
        return float(2 * v ** 2 / (g @ self._A @ g))

    def ftest(self, Lmat):
        """F test of the rows of Lmat jointly, Satterthwaite denominator df (as lmerTest)."""
        from scipy import stats
        Lmat = np.atleast_2d(Lmat)
        q = Lmat.shape[0]
        b = Lmat @ self.fe_params.to_numpy()
        CL = Lmat @ self._cov @ Lmat.T
        F = float(b @ np.linalg.solve(CL, b)) / q
        w, P = np.linalg.eigh(CL)
        nus = np.array([self.df(P[:, m] @ Lmat) for m in range(q)])
        E = np.sum(nus[nus > 2] / (nus[nus > 2] - 2))
        ddf = 2 * E / (E - q) if E > q else np.nan
        return F, q, ddf, float(stats.f.sf(F, q, ddf)) if np.isfinite(ddf) else np.nan


def lmm(df, y, fixed, groups="mouse", nested=True):
    """Linear mixed model y ~ fixed + (1 | mouse) [+ (1 | mouse:age)] (see ``LMM``)."""
    return LMM(df, y, fixed, groups, nested)


SINGULAR = []


def contrast(res, terms):
    """Sum of the named fixed effects (a contrast): estimate, SE, two-sided p from the t
    distribution with Satterthwaite df, and the df."""
    from scipy import stats
    names = list(res.fe_params.index)
    L = np.zeros(len(names))
    for t in terms:
        L[names.index(t)] = 1
    est = float(L @ res.fe_params.to_numpy())
    se = float(np.sqrt(L @ res.cov_params().to_numpy() @ L))
    ddf = res.df(L)
    return est, se, 2 * stats.t.sf(abs(est / se), ddf), ddf


def cell_means(res, factor="group", levels=("ctl", "mp"), ages=AGES):
    """Model-estimated mean of each level at each age, in a model with C(factor) * C(age) or
    C(factor) + C(age) only (the emmeans reading of a percentage; claims, opening comment)."""
    b = res.fe_params
    out = {}
    for a in ages:
        for lv in levels:
            v = b["Intercept"]
            if a != ages[0]:
                v += b.get(f"C(age)[T.{a}]", 0.0)
            if lv != levels[0]:
                v += b.get(f"C({factor})[T.{lv}]", 0.0)
                if a != ages[0]:
                    v += b.get(f"C({factor})[T.{lv}]:C(age)[T.{a}]", 0.0)
            out[(a, lv)] = v
    return pd.Series(out).unstack()


'''
src = src[:a] + new + src[b:]
src = src.replace('''        rows.append((a,) + contrast(res, terms))
    out = pd.DataFrame(rows, columns=["age", "estimate", "se", "p"])''', '''        rows.append((a,) + contrast(res, terms))
    out = pd.DataFrame(rows, columns=["age", "estimate", "se", "p", "df"])''')
open('chehade.py','w').write(src)
EOF
grep -n "LMM_FALLBACKS\|C.contrast\|contrast(" chehade.py reproduce_chehade_2026.ipynb | head
```

```
chehade.py:804:def contrast(res, terms):
chehade.py:844:        rows.append((a,) + contrast(res, terms))
reproduce_chehade_2026.ipynb:615:    "    est, se, p_grp = C.contrast(add, [\"C(group)[T.mp]\"])\n",
reproduce_chehade_2026.ipynb:703:    "    print(col, \"cells\", len(d), \"| log-AUC contrasts (MitoPark minus control):\")\n",
reproduce_chehade_2026.ipynb:743:    "            rows.append((ct, a) + C.contrast(res, terms))\n",
reproduce_chehade_2026.ipynb:1384:    "        est, se, p = C.contrast(add, [\"C(group)[T.mp]\"])\n",
reproduce_chehade_2026.ipynb:1494:    "print(\"mixed models refitted without the mouse:age term:\", C.LMM_FALLBACKS)\n",
```

**Agent calls Bash**

```bash
sed -i 's/            self._A = 2 \* np.linalg.inv(H)  # asymptotic covariance of the variance parameters/            self._A = np.linalg.inv(H)  # asymptotic covariance of the variance parameters/; s/            self._A = 2 \* np.linalg.pinv(H)/            self._A = np.linalg.pinv(H)/' chehade.py && grep -n "_A = " chehade.py
PY=executed/chehade-2026/.venv/bin/python
cat > $TMPDIR/t_lmm.py <<'EOF'
import numpy as np, pandas as pd, time, warnings
warnings.simplefilter("ignore")
import chehade as C
import statsmodels.formula.api as smf
rng = np.random.default_rng(1)
rows=[]
for m in range(24):
    g = "mp" if m%2 else "ctl"; um = rng.normal(0,1.0)
    for a in C.AGES:
        if rng.random()<0.1: continue
        uma = rng.normal(0,0.5); n = rng.integers(20,120)
        eff = (0.8 if (g=="mp" and a>=18) else 0)
        for _ in range(n): rows.append(dict(mouse=f"m{m}",group=g,age=a,y=5+um+uma-eff+rng.normal(0,2)))
df=pd.DataFrame(rows)
t=time.time(); r=C.lmm(df,"y","C(group) * C(age)"); print("fit s", round(time.time()-t,2), "vc", r.vc, r.sigma2)
print(C.age_contrasts(r,"group","mp").round(4))
m=smf.mixedlm("y ~ C(group) * C(age)", df, groups=df.mouse, vc_formula={"age":"0 + C(age)"}, re_formula="1").fit(reml=True)
print(m.fe_params.round(4).values); print(r.fe_params.round(4).values); print("sm vc", m.cov_re.values.ravel(), m.vcomp, m.scale)
print("sm se", m.bse_fe.round(4).values[:3], "mine", np.sqrt(np.diag(r._cov))[:3].round(4))
# simple: per-mouse one obs per age, mouse RE only: group effect df ~ n_mice-2
d2 = df.groupby(["mouse","group","age"]).y.mean().reset_index()
r2 = C.lmm(d2,"y","C(group) + C(age)", nested=False)
print("additive group contrast", C.contrast(r2,["C(group)[T.mp]"]))
# null calibration: false positive rate of 14-week contrast with no group effect, few mice
fp=0; n=200
for it in range(n):
    rows=[]
    for m in range(12):
        g = "mp" if m%2 else "ctl"; um = rng.normal(0,1.0)
        for a in C.AGES:
            uma = rng.normal(0,0.7)
            for _ in range(30): rows.append(dict(mouse=f"m{m}",group=g,age=a,y=um+uma+rng.normal(0,1)))
    d=pd.DataFrame(rows); rr=C.lmm(d,"y","C(group) * C(age)")
    fp += C.contrast(rr,["C(group)[T.mp]"])[2] < 0.05
print("false positive rate at 14w (12 mice):", fp/n, "singular", len(C.SINGULAR))
EOF
cd entries/chehade-2026 && time $PY $TMPDIR/t_lmm.py
```

```
Exit code 1
706:            self._A = np.linalg.inv(H)  # asymptotic covariance of the variance parameters
708:            self._A = np.linalg.pinv(H)
Traceback (most recent call last):
  File "/tmp/claude-1001/t_lmm.py", line 3, in <module>
    import chehade as C
ModuleNotFoundError: No module named 'chehade'

real	0m0.357s
user	0m0.590s
sys	0m0.045s
```

**Agent calls Bash**

```bash
time PYTHONPATH=. executed/chehade-2026/.venv/bin/python $TMPDIR/t_lmm.py
```

```
Exit code 1
fit s 0.3 vc [0.48533043 0.48397385] 3.9804136372732937
   age  estimate      se       p       df    p_bh
0   14   -0.2300  0.4287  0.5930  80.7116  0.7907
1   16    0.0946  0.4259  0.8247  78.4933  0.8247
2   18   -0.6274  0.4242  0.1430  82.0291  0.2859
3   20   -1.1424  0.4288  0.0093  81.1979  0.0373
Traceback (most recent call last):
  File "executed/chehade-2026/.venv/lib/python3.13/site-packages/patsy/compat.py", line 40, in call_and_wrap_exc
    return f(*args, **kwargs)
  File "executed/chehade-2026/.venv/lib/python3.13/site-packages/patsy/eval.py", line 179, in eval
    return eval(code, {}, VarLookupDict([inner_namespace] + self._namespaces))
  File "<string>", line 1, in <module>
TypeError: 'module' object is not callable

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/tmp/claude-1001/t_lmm.py", line 17, in <module>
    m=smf.mixedlm("y ~ C(group) * C(age)", df, groups=df.mouse, vc_formula={"age":"0 + C(age)"}, re_formula="1").fit(reml=True)
[... 53 more lines not kept]
```

**Agent**

Name clash with `import chehade as C` in my test; renaming.

**Agent calls Bash**

```bash
sed -i 's/^import chehade as C/import chehade as CH/; s/\bC\.\(lmm\|AGES\|age_contrasts\|contrast\|SINGULAR\)/CH.\1/g' $TMPDIR/t_lmm.py && time PYTHONPATH=. executed/chehade-2026/.venv/bin/python $TMPDIR/t_lmm.py
```

```
fit s 0.3 vc [0.48533043 0.48397385] 3.9804136372732937
   age  estimate      se       p       df    p_bh
0   14   -0.2300  0.4287  0.5930  80.7116  0.7907
1   16    0.0946  0.4259  0.8247  78.4933  0.8247
2   18   -0.6274  0.4242  0.1430  82.0291  0.2859
3   20   -1.1424  0.4288  0.0093  81.1979  0.0373
[ 4.7729 -0.2721 -0.214  -0.1505  0.214   0.3726 -0.4167 -0.8579]
[ 4.7122 -0.23   -0.1461 -0.1356  0.2587  0.3247 -0.3974 -0.9124]
sm vc [1.37572684] [0.19468397] 3.982470867712324
sm se [0.3743 0.5279 0.2289] mine [0.3044 0.4287 0.3305]
additive group contrast (-0.48540616163670997, 0.4968718012428636, np.float64(0.339268802013691), 21.91381342332692)
false positive rate at 14w (12 mice): 0.06 singular 0

real	0m29.946s
user	1m54.507s
sys	0m0.139s
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t2.py <<'EOF'
import numpy as np, pandas as pd, warnings
warnings.simplefilter("ignore")
import chehade as CH
import statsmodels.formula.api as smf
rng = np.random.default_rng(1)
rows=[]
for m in range(24):
    g = "mp" if m%2 else "ctl"; um = rng.normal(0,1.0)
    for a in CH.AGES:
        if rng.random()<0.1: continue
        uma = rng.normal(0,0.5); n = rng.integers(20,120)
        for _ in range(n): rows.append(dict(mouse=f"m{m}",group=g,age=a,y=5+um+uma+rng.normal(0,2)))
df=pd.DataFrame(rows)
r=CH.lmm(df,"y","C(group) * C(age)")
print("mine", r.vc, r.sigma2, r._profiled(np.sqrt(r.vc/r.sigma2)))
s2=3.9825; print("sm  ", r._profiled(np.sqrt(np.array([1.3757,0.1947])/s2)))
print("truth", r._profiled(np.sqrt(np.array([1.0,0.25])/4)))
# brute force: direct dense REML
import patsy
Y,X=patsy.dmatrices("y ~ C(group) * C(age)", df, return_type='dataframe'); X=X.values; y=Y.values[:,0]
def dense(vm,vma,se):
    N=len(y); V=np.eye(N)*se
    mo=df.mouse.values; ag=df.age.values
    V+=vm*(mo[:,None]==mo[None,:]) + vma*((mo[:,None]==mo[None,:])&(ag[:,None]==ag[None,:]))
    Vi=np.linalg.inv(V); XVX=X.T@Vi@X; b=np.linalg.solve(XVX,X.T@Vi@y); res=y-X@b
    return np.linalg.slogdet(V)[1]+np.linalg.slogdet(XVX)[1]+res@Vi@res
print(len(y))
print("dense mine", dense(*r.vc, r.sigma2), "dense sm", dense(1.3757,0.1947,3.9825))
EOF
PYTHONPATH=. timeout 600 executed/chehade-2026/.venv/bin/python $TMPDIR/t2.py
```

```
Exit code 1
mine [0.48495968 0.48307772] 3.98041450868093 64301.29801689128
sm   75118.5420799278
truth 72179.52818501391
6328
Traceback (most recent call last):
  File "/tmp/claude-1001/t2.py", line 28, in <module>
    print("dense mine", dense(*r.vc, r.sigma2), "dense sm", dense(1.3757,0.1947,3.9825))
                        ~~~~~^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/t2.py", line 24, in dense
    V+=vm*(mo[:,None]==mo[None,:]) + vma*((mo[:,None]==mo[None,:])&(ag[:,None]==ag[None,:]))
           ^^^^^^^^^^^^^^^^^^^^^^
  File "executed/chehade-2026/.venv/lib/python3.13/site-packages/pandas/core/ops/common.py", line 140, in new_method
    return method(self, other)
  File "executed/chehade-2026/.venv/lib/python3.13/site-packages/pandas/core/arraylike.py", line 45, in __eq__
    return self._cmp_method(other, operator.eq)
           ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^
  File "executed/chehade-2026/.venv/lib/python3.13/site-packages/pandas/core/arrays/string_.py", line 1238, in _cmp_method
    ops.raise_if_2d(other)
    ~~~~~~~~~~~~~~~^^^^^^^
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/            Aq = np.eye(len(G)) + b\["ZtZ"\] \* G\[None, :\]/            Aq = np.eye(len(G)) + G[:, None] * b["ZtZ"]  # I + G Z'"'"'Z/' chehade.py && grep -n "Aq = " chehade.py && sed -i 's/mo=df.mouse.values; ag=df.age.values/mo=df.mouse.to_numpy(object); ag=df.age.to_numpy()/' $TMPDIR/t2.py && PYTHONPATH=. timeout 900 executed/chehade-2026/.venv/bin/python $TMPDIR/t2.py
```

```
718:            Aq = np.eye(len(G)) + G[:, None] * b["ZtZ"]  # I + G Z'Z
mine [1.37570958 0.19468536] 3.982470830715812 64278.69756827551
sm   64278.69756834871
truth 64280.70460070164
6328
dense mine 15289.378809544993 dense sm 15289.3788098084
```

**Agent**

Matches statsmodels now. Re-run the comparison and calibration.

**Agent calls Bash**

```bash
time PYTHONPATH=. executed/chehade-2026/.venv/bin/python $TMPDIR/t_lmm.py
```

```
fit s 0.27 vc [1.37569731 0.19468605] 3.9824708479727726
   age  estimate      se       p       df    p_bh
0   14   -0.2721  0.5278  0.6101  28.8761  0.8135
1   16    0.1005  0.5254  0.8497  28.3639  0.8497
2   18   -0.6888  0.5267  0.2013  28.6836  0.4027
3   20   -1.1300  0.5281  0.0409  28.9465  0.1637
[ 4.7729 -0.2721 -0.214  -0.1505  0.214   0.3726 -0.4167 -0.8579]
[ 4.7729 -0.2721 -0.214  -0.1505  0.214   0.3726 -0.4167 -0.8579]
sm vc [1.37572684] [0.19468397] 3.982470867712324
sm se [0.3743 0.5279 0.2289] mine [0.3742 0.5278 0.2288]
additive group contrast (-0.48540616163670997, 0.4968718012428636, np.float64(0.339268802013691), 21.91381342332692)
false positive rate at 14w (12 mice): 0.05 singular 0

real	0m28.201s
user	1m47.754s
sys	0m0.137s
```

**Agent calls Bash**

```bash
PYTHONPATH=. executed/chehade-2026/.venv/bin/python -c "
import chehade as C
m=C.load_mice(); print(m.columns.tolist()); print(m.head(5).to_string())"
```

```
['MouseID', 'group', 'celltype', '14w', '16w', '18w', '20w', 'mouse']
   MouseID     group celltype  14w  16w  18w  20w    mouse
0  ncb1828   control      CSp   no  yes  yes  yes  ncb1828
1  ncb1830   control      CSp   no  yes  yes  yes  ncb1830
2  ncb1940  MitoPark      CSp  yes  yes  yes  yes  ncb1940
3  ncb2061   control      CSp  yes  yes  yes  yes  ncb2061
4  ncb2064  MitoPark      CSp  yes  yes  yes  yes  ncb2064
```

**Agent calls Bash**

```bash
cd executed/chehade-2026 && python - 2>&1 <<'EOF' | tail -30
import sys; sys.path.insert(0,'entries/chehade-2026')
EOF
PYTHONPATH=entries/chehade-2026 timeout 300 .venv/bin/python - <<'EOF'
import chehade as C, requests, h5py, remfile
a=C.dandi_assets()
for asset in a[:3]+a[-2:]:
    s3=requests.head(f"https://api.dandiarchive.org/api/assets/{asset['asset_id']}/download/",allow_redirects=True,timeout=60).url
    with h5py.File(remfile.File(s3),"r") as f:
        out=[]
        def v(n,o):
            if 'device' in n.lower() or 'imaging_plane' in n.lower():
                if isinstance(o,h5py.Dataset): out.append((n,o[()]))
                else: out.append((n,dict(o.attrs)))
        f['general'].visititems(v)
        print(asset['path']); [print('  ',x) for x in out]
EOF
```

```
sub-ncb1788/sub-ncb1788_ses-Session-20231018-ncb1788_ophys.nwb
   ('devices', {})
   ('devices/InscopixMiniscope', {'description': 'nVue 1.0 and 2.0 - prism grin lens 4x1mm', 'manufacturer': 'Inscopix', 'namespace': 'core', 'neurodata_type': 'Device', 'object_id': 'daf0eeb0-55b0-4264-910d-806b8a84f83f'})
sub-ncb1788/sub-ncb1788_ses-Session-20231005-ncb1788_ophys.nwb
   ('devices', {})
   ('devices/InscopixMiniscope', {'description': 'nVue 1.0 and 2.0 - prism grin lens 4x1mm', 'manufacturer': 'Inscopix', 'namespace': 'core', 'neurodata_type': 'Device', 'object_id': 'b8da92a2-c56e-4956-aa51-1b7c16b661e4'})
sub-ncb1789/sub-ncb1789_ses-Session-20230909-ncb1789_ophys.nwb
   ('devices', {})
   ('devices/InscopixMiniscope', {'description': 'nVue 1.0 and 2.0 - prism grin lens 4x1mm', 'manufacturer': 'Inscopix', 'namespace': 'core', 'neurodata_type': 'Device', 'object_id': 'a0a10423-de62-4db9-8740-a4950351b88e'})
sub-ncb2769/sub-ncb2769_ses-18w-ncb2769-20250613-154239_ophys.nwb
   ('devices', {})
   ('devices/InscopixMiniscope', {'description': 'nVue 1.0 and 2.0 - prism grin lens 4x1mm', 'manufacturer': 'Inscopix', 'namespace': 'core', 'neurodata_type': 'Device', 'object_id': '9c7c43ab-d278-43cb-b86f-f1bba07fa14d'})
sub-ncb2769/sub-ncb2769_ses-20w-ncb2769-20250626-161530_ophys.nwb
   ('devices', {})
   ('devices/InscopixMiniscope', {'description': 'nVue 1.0 and 2.0 - prism grin lens 4x1mm', 'manufacturer': 'Inscopix', 'namespace': 'core', 'neurodata_type': 'Device', 'object_id': '625169af-545b-4dfd-8ad7-a95ce9245f90'})
```

**Agent calls Bash**

```bash
cd entries/chehade-2026 && python - <<'EOF'
src=open('chehade.py').read()
def rep(a,b,count=1):
    global src
    assert src.count(a)==count, (a, src.count(a))
    src=src.replace(a,b)
rep('''def noise_sd(x, lo=0.25, hi=0.5):
    """Noise SD from the power spectrum between lo and hi of the sampling rate,
    median method (paper, Methods: "median method for estimating pixel noise,
    with a minimum noise frequency of 0.25 and a maximum noise frequency of 0.5";
    implemented as CaImAn's get_noise_fft, which the IDEAS deconvolution is built on:
    assumption about the implementation)."""
    T = x.shape[0]
    ff = np.fft.rfftfreq(T)  # cycles per sample, 0 to 0.5
    ind = (ff > lo) & (ff <= hi)
    psd = (np.abs(np.fft.rfft(x - x.mean(0), axis=0)) ** 2) / T
    return np.sqrt(np.median(psd[ind] / 2, axis=0) * 2)''',
'''def noise_sd(x, lo=0.25, hi=0.5):
    """Noise SD from the power spectral density between lo and hi of the sampling rate,
    median method (paper, Methods: "median method for estimating pixel noise, with a minimum
    noise frequency of 0.25 and a maximum noise frequency of 0.5"). The IDEAS Deconvolution
    workflow calls CaImAn's constrained_foopsi with noise_method and noise_range
    (github.com/inscopix/ideas-toolbox-caiman, toolbox/tools/caiman_isx_academic.py), whose
    noise estimate is GetSn: Welch's PSD (scipy defaults) and sqrt(median(PSD / 2)), which is
    the SD for white noise. Repeated here as GetSn; x is frames, or frames x cells."""
    from scipy import signal
    ff, P = signal.welch(x, axis=0)
    ind = (ff > lo) & (ff < hi)
    return np.sqrt(np.median(P[ind] / 2, axis=0))''')
rep('''def peri_classify(x, events, rng, n_shuffle=1000, alpha=0.05):''','''def peri_ideas(x, events, rng, n_shuffle=1000, alpha=0.05):
    """Classification as the IDEAS peri-event workflow does it
    (github.com/inscopix/ideas-neural-circuit-analysis, analysis/peri_event_workflow.py, read at
    commit 7bb9d811): the statistic is the mean over events of post minus pre, the pre window
    -1 to 0 s and the post window 0 to +1 s, both including the event frame (21 samples each at
    20 Hz); the null comes from 1000 circular shifts of the whole event train by a random
    offset (np.roll of the one-hot event vector, which keeps the inter-event intervals),
    dropping shifted events without a complete window; a cell is up when the fraction of the
    null below its value is above 1 - alpha/2, down when it is below alpha/2
    (compute_statistical_metrics). x: frames x cells; events: frame indices with a full window."""
    T = x.shape[0]
    cs = np.vstack([np.zeros((1, x.shape[1])), np.cumsum(x, 0)])
    e = np.arange(WIN, T - WIN)
    diff = np.full((T, x.shape[1]), np.nan)
    diff[e] = (cs[e + WIN + 1] - cs[e]) / (WIN + 1) - (cs[e + 1] - cs[e - WIN]) / (WIN + 1)
    ev = np.asarray(events)
    obs = diff[ev].mean(0)
    null = np.empty((n_shuffle, x.shape[1]))
    for i in range(n_shuffle):
        s = (ev + rng.integers(0, T)) % T
        s = s[(s >= WIN) & (s < T - WIN)]
        null[i] = diff[s].mean(0) if len(s) else np.nan
    null = null[np.isfinite(null[:, 0])]
    above = (obs[None, :] > null).mean(0)
    cat = np.zeros(x.shape[1], int)
    cat[(1 - above) < alpha / 2] = 1
    cat[(above < alpha / 2) & ~((1 - above) < alpha / 2)] = -1
    return cat


def peri_classify(x, events, rng, n_shuffle=1000, alpha=0.05):''')
# process_session
rep('''def process_session(key, t, tr, reach_all, seeds):''','''def process_session(key, t, tr, reach_all, seeds, red=None):''')
rep('''    seeds: dict of the claims' seeds ('peri', 'rus', 'log'), each session's generators
    derived from the claim's seed and the session index.
    """''','''    seeds: dict of the claims' seeds ('peri', 'rus', 'log'), each session's generators
    derived from the claim's seed and the session index; red: tdTomato label per accepted cell.
    """''')
rep('''    cells = {}
    base = baselines(tr)''','''    cells = {}
    # scale of the deposited traces: per-cell median and noise SD (GetSn)
    cells["median"], cells["sn"] = np.median(tr, 0), noise_sd(tr)
    base = baselines(tr)''')
rep('''    if len(ev) >= 2:
        for off in SEED_OFFSETS:
            cats, avg, trials = peri_classify(xs, ev, np.random.default_rng((seeds["peri"] + off, *k)))
            sfx = "" if off == 0 else f"_s{off}"
            cells["cat_a" + sfx], cells["cat_b" + sfx] = cats["a"], cats["b"]''','''    if len(ev) >= 2:
        for off in SEED_OFFSETS:
            cats, avg, trials = peri_classify(xs, ev, np.random.default_rng((seeds["peri"] + off, *k)))
            sfx = "" if off == 0 else f"_s{off}"
            cells["cat_a" + sfx], cells["cat_b" + sfx] = cats["a"], cats["b"]
            cells["cat_i" + sfx] = peri_ideas(xs, ev, np.random.default_rng((seeds["peri"] + 2 + off, *k)))''')
rep('''    # logistic regression: isolated reaches, z-scored traces (NaN set to 0)
    if len(ev) >= 5:
        Xr = segments(z, ev)
        reach_seg = np.zeros(T, bool)
        for c in ev:
            reach_seg[c - WIN:c + WIN] = True
        res = {}
        for reading, forbid in (("a", ~m_non | reach_seg), ("b", reach_seg)):''','''    # logistic regression: isolated reaches, z-scored traces (NaN set to 0)
    out["n_segments_available"] = {}
    if len(ev) >= 5:
        Xr = segments(z, ev)
        # non-reach windows may not overlap the 2-s window of any reach, isolated or not
        # ("periods without reaching", Methods, Binomial logistic regression)
        reach_seg = np.zeros(T, bool)
        for c in np.searchsorted(t, reach_all):
            reach_seg[max(c - WIN, 0):c + WIN] = True
        res = {}
        for reading, forbid in (("a", ~m_non | reach_seg), ("b", reach_seg)):''')
rep('''                cen = nonreach_centers(T, forbid, len(ev), g)
                if len(cen) < len(ev):''','''                cen = nonreach_centers(T, forbid, len(ev), g)
                out["n_segments_available"][reading] = len(nonreach_centers(T, forbid, 10**6, np.random.default_rng(0)))
                if len(cen) < len(ev):''')
rep('''        out["logit"] = res
    return out''','''        out["logit"] = res
    # pairwise correlations of tdTomato-labelled cells (supp3; 01_Compute_Correlations.R): raw
    # traces in the longest reach epoch and the longest non-reach epoch
    if red is not None and np.nansum(red) >= 2:
        rc = {}
        for name, spans in (("reach", reach_sp), ("non", non_sp)):
            if not spans:
                continue
            a, b = max(spans, key=lambda s: s[1] - s[0])
            m = (t >= a) & (t < b)
            x = tr[m][:, np.asarray(red) == 1]
            if m.sum() < 3:
                continue
            r = np.corrcoef(x.T)
            iu = np.triu_indices(x.shape[1], 1)
            rc[name] = dict(r=r[iu].astype(np.float32), i=iu[0], j=iu[1], length=b - a)
        out["corr"] = rc
    return out''')
open('chehade.py','w').write(src)
EOF
grep -n "nonreach_centers(T, forbid, 10" chehade.py
```

```
674:                out["n_segments_available"][reading] = len(nonreach_centers(T, forbid, 10**6, np.random.default_rng(0)))
```

**Agent calls Bash**

```bash
python - <<'EOF'
src=open('chehade.py').read()
src=src.replace('''                out["n_segments_available"][reading] = len(nonreach_centers(T, forbid, 10**6, np.random.default_rng(0)))''','''                out["n_segments_available"][reading] = max_windows(forbid)''')
src=src.replace('''def logistic_session(''','''def max_windows(forbidden_mask):
    """Most non-overlapping 2-s windows of allowed frames (greedy from the start, which is
    optimal for windows of equal length)."""
    n, run = 0, 0
    for f in forbidden_mask:
        run = 0 if f else run + 1
        if run == 2 * WIN:
            n, run = n + 1, 0
    return n


def logistic_session(''')
src=src.replace('''    """Magnitude of modulation, the 'difference in dF/F between the +1 and -1 s
    windows' (paper). (a)''','''    """Magnitude of modulation, the 'difference in dF/F between the +1 and -1 s
    windows' (paper), here in the units of the trace given (the deposited CNMF-E traces are
    not dF/F; the notebook also divides by each cell's noise SD). (a)''')
open('chehade.py','w').write(src)
EOF
grep -n "def max_windows\|noise SD). (a)" chehade.py
```

```
370:    not dF/F; the notebook also divides by each cell's noise SD). (a) mean over 0 to +1 s minus mean over -1 to 0 s of the
527:def max_windows(forbidden_mask):
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev1.py <<'EOF'
import os, time, pickle, resource, zlib
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[v]="1"
import numpy as np, chehade as C
rng=np.random.default_rng(5)
x=rng.normal(size=(24000,200)); x=np.apply_along_axis(lambda c: np.convolve(c,np.ones(5)/5,'same'),0,x)
ev=np.sort(rng.choice(np.arange(40,23900),60,replace=False))
t=time.time(); cat=C.peri_ideas(x,ev,np.random.default_rng(1)); print("ideas on noise: modulated", (cat!=0).mean(), round(time.time()-t,1),"s")
print("GetSn on white sigma=2:", C.noise_sd(rng.normal(0,2,20000)))
seed=lambda c: zlib.crc32(f"chehade-2026/{c}".encode())
SEEDS=dict(peri=seed("fig4d-fewer-modulated-pyramidal"),rus=seed("fig2jk-rusboost-decodes-reaches"),log=seed("fig7a-reach-decoding-accurate"))
reach_v1=C.load_reaches(); new=C.load_reaches_latest(); cl=C.load_cell_lists()
only={(14,"ncb2061"),(18,"ncb2746")}
out={}
for age,mouse,tt,names,status,tr in C.iter_traces(only):
    k=(age,mouse); good=~np.isnan(tr).any(1); acc=status=="accepted"
    reach=np.sort(reach_v1[k]) if len(reach_v1[k])!=10 else np.sort(new[k].t.to_numpy())
    red=cl[k].Red.to_numpy()[acc]
    t0=time.time(); r=C.process_session(k,tt[good],tr[good][:,acc],reach,SEEDS,red); print(k, tr.shape, "process s", round(time.time()-t0))
    out[k]=(r, red)
    c=r["cells"]; print(" mod i/a/b", (c.cat_i!=0).mean().round(3),(c.cat_a!=0).mean().round(3),(c.cat_b!=0).mean().round(3), "agree i-b", (c.cat_i==c.cat_b).mean().round(3))
    print(" segs", r["n_segments_available"], "isolated", r["n_isolated"], {kk:(v["bal"] if v else None) for kk,v in r.get("logit",{}).items()})
    print(" corr", {kk:(len(v["r"]), round(float(np.nanmedian(v["r"])),3), v["length"]) for kk,v in r.get("corr",{}).items()})
    print(" sn median", np.median(c.sn), "trace median", np.median(c["median"]))
pickle.dump(out,open(os.environ["TMPDIR"]+"/dev1.pkl","wb"))
print("peak MB", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1000)
EOF
time PYTHONPATH=. executed/chehade-2026/.venv/bin/python $TMPDIR/dev1.py
```

```
entries/chehade-2026/chehade.py:142: DtypeWarning: Columns (1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 6, 7: 7, 8: 8, 9: 9, 10: 10, 11: 11, 12: 12, 13: 13, 14: 14, 15: 15, 16: 16, 17: 17, 18: 18, 19: 19, 20: 20, 21: 21, 22: 22, 23: 23, 24: 24, 25: 25, 26: 26, 27: 27, 28: 28, 29: 29, 30: 30, 31: 31, 32: 32, 33: 33, 34: 34, 35: 35, 36: 36, 37: 37, 38: 38, 39: 39, 40: 40, 41: 41, 42: 42, 43: 43, 44: 44, 45: 45, 46: 46, 47: 47, 48: 48, 49: 49, 50: 50, 51: 51, 52: 52, 53: 53, 54: 54, 55: 55, 56: 56, 57: 57, 58: 58, 59: 59, 60: 60, 61: 61, 62: 62, 63: 63, 64: 64, 65: 65, 66: 66, 67: 67, 68: 68, 69: 69, 70: 70, 71: 71, 72: 72, 73: 73, 74: 74, 75: 75, 76: 76, 77: 77, 78: 78, 79: 79, 80: 80, 81: 81, 82: 82, 83: 83, 84: 84, 85: 85, 86: 86, 87: 87, 88: 88, 89: 89, 90: 90, 91: 91, 92: 92, 93: 93, 94: 94, 95: 95, 96: 96, 97: 97, 98: 98, 99: 99, 100: 100, 101: 101, 102: 102, 103: 103, 104: 104, 105: 105, 106: 106, 107: 107, 108: 108, 109: 109, 110: 110, 111: 111, 112: 112, 113: 113, 114: 114, 115: 115, 116: 116, 117: 117, 118: 118, 119: 119, 120: 120, 121: 121, 122: 122, 123: 123, 124: 124, 125: 125, 126: 126, 127: 127, 128: 128, 129: 129, 130: 130, 131: 131, 132: 132, 133: 133, 134: 134, 135: 135, 136: 136, 137: 137, 138: 138, 139: 139, 140: 140, 141: 141, 142: 142, 143: 143, 144: 144, 145: 145, 146: 146, 147: 147, 148: 148, 149: 149, 150: 150, 151: 151, 152: 152, 153: 153, 154: 154, 155: 155, 156: 156, 157: 157, 158: 158, 159: 159, 160: 160, 161: 161, 162: 162, 163: 163, 164: 164, 165: 165, 166: 166, 167: 167, 168: 168, 169: 169, 170: 170, 171: 171, 172: 172, 173: 173, 174: 174, 175: 175, 176: 176, 177: 177, 178: 178, 179: 179, 180: 180, 181: 181, 182: 182, 183: 183, 184: 184, 185: 185, 186: 186, 187: 187, 188: 188, 189: 189, 190: 190, 191: 191, 192: 192, 193: 193, 194: 194, 195: 195, 196: 196, 197: 197, 198: 198, 199: 199, 200: 200, 201: 201, 202: 202, 203: 203, 204: 204, 205: 205, 206: 206, 207: 207, 208: 208, 209: 209, 210: 210, 211: 211, 212: 212, 213: 213, 214: 214, 215: 215, 216: 2
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python - <<'EOF'
import json
p='reproduce_chehade_2026.ipynb'
nb=json.load(open(p))
c=nb['cells'][13]; s=''.join(c['source'])
s=s.replace("futures[k] = pool.submit(C.process_session, k, t[good], tr[good][:, acc], reach, SEEDS)","futures[k] = pool.submit(C.process_session, k, t[good], tr[good][:, acc], reach, SEEDS, red)")
c['source']=s.splitlines(keepends=True)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
# dev script: cells 1..18 code
code=[''.join(nb['cells'][i]['source']) for i in range(0,19) if nb['cells'][i]['cell_type']=='code']
import os
open(os.environ['TMPDIR']+'/mainpass.py','w').write('\n\n'.join(code)+'''

import pickle, os
pickle.dump(dict(results=results, sessions=sessions, cells=cells, S=S, mice=mice, dandi=dandi, reach_v1=reach_v1, reach_new=reach_new, same=same, cell_lists=cell_lists, SEEDS=SEEDS, SEED_CLUSTER=SEED_CLUSTER), open(os.environ["TMPDIR"] + "/state.pkl", "wb"))
print("saved")
''')
EOF
git diff --stat; tail -c 200 reproduce_chehade_2026.ipynb | od -c | tail -3
```

```
Sun Dec 13 01:14:30 UTC 2026
 entries/chehade-2026/chehade.py                   | 302 ++++++++++++++++++----
 entries/chehade-2026/reproduce_chehade_2026.ipynb |   2 +-
 tools/build_site.py                               |  15 +-
 tools/site_assets/app.css                         |  13 +-
 4 files changed, 268 insertions(+), 64 deletions(-)
0000260  \n       "   n   b   f   o   r   m   a   t   _   m   i   n   o
0000300   r   "   :       5  \n   }  \n
0000310
```

**Agent calls Bash**

```bash
time PYTHONPATH=. timeout 2700 executed/chehade-2026/.venv/bin/python -W ignore $TMPDIR/mainpass.py 2>&1 | grep -v DtypeWarning | grep -v "arr = pd.read_csv" | tail -60
```

```
43  20w_ncb2067            7            4              4            4            5            2.66
44  20w_ncb2691          104           81             81           72           82            1.00
45  20w_ncb2746           97           83             83           73           84            1.09
sessions where the newest file = reaches isolated by 1 s, less one: 46 of 46
sessions where it equals the 2-s rule of the Methods: 3
streamed in 1410 s
done in 1421 s; peak memory (MB) 1739
age              14  16  18  20
cohort group                   
CSp    MitoPark   7   7   7   7
       control    5   6   6   6
IT     MitoPark   6   5   6   5
       control    6   8   8   8
sessions: 103 | mice: 28 | accepted cells: 12326 | red accepted: 2031
frame interval (s): median 0.049957275390625 range 0.049957275390625 0.049957275390625 -> 20.01710445937691 Hz
trace rows equal DANDI frames: 103 of 103 linked
Zenodo sessions with no DANDI file: []
DANDI genotype agrees with the mouse table: 103 of 103
DANDI cell type agrees: 103
cell lists match trace headers (names, status): 103 True of 103
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
PYTHONPATH=. executed/chehade-2026/.venv/bin/python - <<'EOF'
import chehade as C, pandas as pd
x=pd.ExcelFile(C._open("Source data of main figures.xlsx"))
print([s for s in x.sheet_names if s.startswith("Fig5")])
for s in [s for s in x.sheet_names if s.startswith("Fig5")]:
    d=pd.read_excel(x, sheet_name=s, header=None)
    print("==", s, d.shape); print(d.head(6).to_string()[:1500])
EOF
```

```
['Fig5.B', 'Fig5.C', 'Fig5.D']
== Fig5.B (46, 39)
           0                 1                  2          3                  4          5                  6          7                  8   9           10                11                 12         13                 14         15                 16         17                 18  19          20                21                 22         23                 24         25                 26         27                 28  29          30                31                 32         33                 34         35                 36         37                 38
0  C1 on plot               NaN                NaN        NaN                NaN        NaN                NaN        NaN                NaN NaN  C2 on plot               NaN                NaN        NaN                NaN        NaN                NaN        NaN                NaN NaN  C3 on plot               NaN                NaN        NaN                NaN        NaN                NaN        NaN                NaN NaN  C4 on plot               NaN                NaN        NaN                NaN        NaN                NaN        NaN                NaN
1         NaN  mouseID: ncb2691                NaN        NaN                NaN        NaN                NaN        NaN                NaN NaN         NaN  mouseID: ncb2691                NaN        NaN                NaN        NaN                NaN        NaN                NaN NaN         NaN  mouseID: ncb2691                NaN        NaN             
== Fig5.C (148, 12)
         0         1            2         3            4         5            6         7            8   9               10             11
0       NaN  14 weeks          NaN  16 weeks          NaN  18 weeks          NaN  20 weeks          NaN NaN             NaN            NaN
1  mouse ID   cell ID  modulation    cell ID  modulation    cell ID  modulation    cell ID  modulation  NaN             NaN            NaN
2   ncb1828 
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd ../../claims && python - <<'EOF'
import yaml
c=yaml.safe_load(open('chehade-2026.yaml'))
for cl in c['claims']:
    if cl['id'].startswith('fig5') or cl['id'] in ('fig4d-fewer-modulated-pyramidal','fig4l-csp-fewer-modulated'):
        print(yaml.safe_dump(cl, width=110, sort_keys=False)); print('-----')
EOF
grep -n "kind: link\|^- id:" chehade-2026.yaml | head -40
```

```
id: fig4d-fewer-modulated-pyramidal
statement: Among all M1 pyramidal neurons, 56% to 64% were non-modulated by grasp onset in control mice across ages,
  against more than 75% in MitoPark mice at 14 and 16 weeks and more than 80% at 18 and 20 weeks; the proportion
  of movement-modulated neurons decreased gradually.
source: Figure 4D; Results, Impaired movement encoding by CSp neurons in Parkinsonism, paragraph 1
quote: "56%\u201364% of M1 pyramidal neurons in control mice across ages were characterized as non-modulated. This\
  \ proportion exceeded 75% in 14- and 16-week-old MitoPark mice and > 80% in the 18- and 20-week-old groups"
statistics:
- about: control against MitoPark distribution of up, down and non-modulated cells at each age (Source Data Table,
    chi-square(2) = 80.82, 74.67, 494.4 and 178.5)
  test: Chi-square test
  p: 0.0001
  p_relation: <
expected:
- quantity: control non-modulated proportion, lowest age
  value: 56
  tolerance: 5.6
  unit: percent
- quantity: control non-modulated proportion, highest age
  value: 64
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
date -u
```

```
Sun Dec 13 01:40:24 UTC 2026
```

**Agent calls Bash**

```bash
cd ../entries/chehade-2026 && python - <<'EOF'
src=open('chehade.py').read()
src=src.replace('''        self.names = list(X.columns)
        Xa, ya''','''        self.names = list(X.columns)
        self.design_info = X.design_info
        Xa, ya''')
a=src.index('def cell_means('); b=src.index('def age_contrasts(')
src=src[:a]+'''def predict(res, newdf):
    """Model-estimated means (fixed effects only) for the rows of newdf, as emmeans gives for
    the cells of the design (the second reading of a percentage; claims, opening comment)."""
    import patsy
    X = patsy.build_design_matrices([res.design_info], newdf, return_type="dataframe")[0]
    return X.to_numpy() @ res.fe_params.to_numpy()


'''+src[b:]
open('chehade.py','w').write(src)
EOF
grep -n "def predict\|design_info" chehade.py
```

```
734:        self.design_info = X.design_info
885:def predict(res, newdf):
889:    X = patsy.build_design_matrices([res.design_info], newdf, return_type="dataframe")[0]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
nb=json.load(open('reproduce_chehade_2026.ipynb'))
for i in [0,18,19,20,22,28,44,68,77]:
    print(f"=== cell {i}"); print(''.join(nb['cells'][i]['source']))
EOF
```

```
=== cell 0
# Reproducing Chehade et al. (2026) on DANDI:002042 and the paper's Zenodo deposit

Paper: Chehade, Berezhnoi, Somavarapu, Wang, Jiang, Chen, Risk, Wichmann and Chu (2026), "Emergence of Task-Related Motor Cortical Dysfunction in Mice with Progressive Parkinsonism", bioRxiv preprint, doi:10.64898/2026.05.29.728524. The claims file (`claims/chehade-2026.yaml`) was written from version 1 of the preprint as served by PubMed Central, with its two supplements, and from the code and Source Data in Zenodo record 20213678.

Dataset: DANDI:002042, version 0.261028.2212, the only published version (the paper cites no version; the draft has the same 103 assets). It holds the raw one-photon videos of 103 sessions of 28 mice, with subject metadata, and no cell traces, cell labels or behaviour.

The analysis therefore runs on the paper's own deposit on Zenodo (concept 18295485), which holds the CNMF-E traces of the same 103 sessions, the cell lists with their green and red channel status, the reach times and the mouse table:

- record 20213678, the version the paper's Key Resource Table cites and the one contemporary with this text: traces, cell lists, mouse table, the reach times of the CSp cohort, the Source Data used to number clusters. Its reach files of the IT cohort are one placeholder list (see the finding below).
- record 24798336, the newest version, which the concept DOI in the paper's Data and code availability statement resolves to: the reach times of the IT cohort (a subset of reaches, see below). Its traces and cell lists are byte-identical to 20213678 (same MD5).

Each DANDI file is linked to a trace file by subject and age and checked by its frame count.

| Claim | Tested here |
|---|---|
| fig1-14wk-similar, fig1-reaching-declines | blocked: no deposit holds every reach with its outcome |
| fig2jk-rusboost-decodes-reaches, fig2m-reach-epoch-duration | tested |
| fig2n, fig2o, supp2bc, fig3cg, fig3d, fig3h, supp2dg (Ca2+ events) | tested |
| supp3-pairw
[... 117 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/ed && cat > $TMPDIR/ed/edit1.py <<'PYEOF'
import json
p='reproduce_chehade_2026.ipynb'
nb=json.load(open(p))
cells=nb['cells']
def src(i): return ''.join(cells[i]['source'])
def setsrc(i,s): cells[i]['source']=s.strip('\n').splitlines(keepends=True)
def find_tag(tag):
    for i,c in enumerate(cells):
        if tag in (c.get('metadata',{}).get('tags') or []): return i
    raise KeyError(tag)
def find_md(start):
    for i,c in enumerate(cells):
        if c['cell_type']=='markdown' and src(i).startswith(start): return i
    raise KeyError(start)
def rep(i,a,b):
    s=src(i); assert a in s,(i,a); setsrc(i,s.replace(a,b))
def code(s,tags=None):
    c={"cell_type":"code","execution_count":None,"metadata":{},"outputs":[],"source":s.strip('\n').splitlines(keepends=True)}
    if tags: c['metadata']['tags']=tags
    return c
def md(s): return {"cell_type":"markdown","metadata":{},"source":s.strip('\n').splitlines(keepends=True)}

# ---- trace scale (B6), after the clock check cell
i=[j for j,c in enumerate(cells) if src(j).startswith("# Clock check")][0]
cells.insert(i+1, code('''
# Scale of the deposited traces (helper chehade.noise_sd, CaImAn GetSn): per-cell median and noise
# SD, summarised per session, by cohort, group and recording year (the DANDI files name the device
# "nVue 1.0 and 2.0" for every session, so the version of a session is not recorded).
year = {(r.subject, r.age_w): str(r.start)[:4] for r in dandi.itertuples()}
sc = (pd.DataFrame([dict(session=f"{k[0]}w_{k[1]}", cohort=mice.loc[k[1], "celltype"], group=mice.loc[k[1], "grp"],
                         year=year.get((k[1], k[0]), "?"), median=np.median(r["cells"]["median"]),
                         noise_sd=np.median(r["cells"]["sn"])) for k, r in results.items()]))
print(sc.groupby(["cohort", "group", "year"])[["median", "noise_sd"]].agg(["median", "min", "max", "count"]).round(3).to_string())
print("per-cell noise SD over all cells: quantiles 1, 50, 99%:", np.round(np.quantile(cells_sn := np.concatenate([r["cells"]["sn"] for r in results.values()]), [0.01, 0.5, 0.99]), 3))
'''))

# ---- fig1: model the CSp reach counts
i=find_tag('claim:fig1-14wk-similar')
setsrc(i, src(i) + '''
# the reach-count half, CSp cohort only: n_reach ~ group * age + (1 | mouse), Satterthwaite df, BH across ages
rc = rc.assign(group=rc.group.map({"control": "ctl", "MitoPark": "mp"}), n_reach=rc.n_reach.astype(float))
res = C.lmm(rc, "n_reach", "C(group) * C(age)", nested=False)
ac = C.age_contrasts(res, "group", "mp")
m = rc.groupby(["age", "group"]).n_reach.mean().unstack()
ac["ratio_mp_ctl"] = (m.mp / m.ctl).to_numpy()
ac["n_ctl"], ac["n_mp"] = rc.groupby(["age", "group"]).size().unstack().ctl.to_numpy(), rc.groupby(["age", "group"]).size().unstack().mp.to_numpy()
print("total reaches, CSp cohort, MitoPark minus control:")
print(ac.round(4).to_string())
''')

# ---- events: helpers
i=[j for j,c in enumerate(cells) if src(j).startswith("def clean(")][0]
setsrc(i, '''
def clean(df, col, k=3.0, by=("group", "age")):
    keep = df.groupby(list(by))[col].transform(lambda v: pd.Series(C.mad_keep(v.to_numpy(), k), index=v.index))
    return df[keep.astype(bool) & df[col].notna()]

def reductions(df, col):
    """Reading 1 of a percentage: per-cell means (claims, opening comment)."""
    m = df.groupby(["age", "group"])[col].mean().unstack()
    return (100 * (1 - m.mp / m.ctl)).round(1)

def model_reductions(res):
    """Reading 2: the model's estimated means of each group and age (emmeans)."""
    new = pd.DataFrame([(a, g) for a in C.AGES for g in ("ctl", "mp")], columns=["age", "group"])
    new["m"] = C.predict(res, new)
    m = new.set_index(["age", "group"]).m.unstack()
    return (100 * (1 - m.mp / m.ctl)).round(1)

def freq_claim(col, k=3.0, sub=None):
    df = cells if sub is None else sub
    d = clean(df, col, k)
    full = C.lmm(d, col, "C(group) * C(age)")
    names = list(full.fe_params.index)
    Lm = np.array([[1.0 if n == m else 0.0 for n in names] for m in names if m.startswith("C(group)[T.mp]:")])
    F, q, ddf, p_int = full.ftest(Lm)
    add = C.lmm(d, col, "C(group) + C(age)")
    est, se, p_grp, df_grp = C.contrast(add, ["C(group)[T.mp]"])
    ac = C.age_contrasts(full, "group", "mp")
    if p_int >= 0.05:  # the criterion: group effect from the additive model
        holds = (est < 0) and (p_grp < 0.05)
    else:  # interaction significant: the group effect is read from the age contrasts of the full model
        holds = bool(((ac.estimate < 0) & (ac.p_bh < 0.05)).all())
    return dict(n=len(d), dropped=len(df[df[col].notna()]) - len(d), F_int=F, ddf_int=ddf, p_int=p_int, group_est=est,
                p_group=p_grp, df_group=df_grp, holds=holds, red=reductions(d, col), red_model=model_reductions(full),
                red_add=model_reductions(add), ac=ac)

def show(res, expected=None):
    print(f"  cells {res['n']} (outliers dropped {res['dropped']}); interaction F = {res['F_int']:.2f}, ddf {res['ddf_int']:.1f}, "
          f"p = {res['p_int']:.4g}; group effect (additive model) {res['group_est']:.3f} events/min, df {res['df_group']:.1f}, "
          f"p = {res['p_group']:.4g}; group effect holds by the criterion: {res['holds']}")
    for lab, r in (("per-cell means", res["red"]), ("model means (group x age)", res["red_model"]), ("model means (additive)", res["red_add"])):
        txt = f"  reduction (%), {lab}: {r.to_dict()}"
        if expected is not None:
            txt += f" | within tolerance: {int(sum(abs(r[a] - e) <= 0.1 * e for a, e in zip(C.AGES, expected)))} of 4"
        print(txt)
    print("  age contrasts (MitoPark minus control) [age, estimate, p, df, BH p]:", res["ac"][["age", "estimate", "p", "df", "p_bh"]].round(4).values.tolist())
''')
i=find_tag('claim:fig2n-nonreach-event-frequency')
rep(i,'show(freq_claim(col, k))','show(freq_claim(col, k), [12, 11, 10, 20])')
i=find_tag('claim:fig2o-reach-event-frequency')
rep(i,'show(freq_claim(col, k))','show(freq_claim(col, k), [15, 16, 20, 25])')
rep(i,'''print("reach minus non-reach reduction (percentage points):", (rr - rn).round(1).to_dict())''','''print("reach minus non-reach reduction (percentage points, noise SD):", (rr - rn).round(1).to_dict())
rn = reductions(clean(cells, "freq_non_trace"), "freq_non_trace")
rr = reductions(clean(cells, "freq_reach_trace"), "freq_reach_trace")
print("reach minus non-reach reduction (percentage points, trace SD):", (rr - rn).round(1).to_dict())''')

# subtype test with model reductions
i=[j for j,c in enumerate(cells) if src(j).startswith("def subtype_test(")][0]
rep(i,'''    out["reduction_pct"] = (100 * (1 - m.mp / m.ctl)).to_numpy() if not log else np.nan''','''    out["reduction_pct"] = (100 * (1 - m.mp / m.ctl)).to_numpy() if not log else np.nan
    new = pd.DataFrame([(ct, a, g) for ct in ("CSp", "IT") for a in C.AGES for g in ("ctl", "mp")], columns=["ct", "age", "group"])
    new["m"] = C.predict(res, new)
    mm = new.set_index(["ct", "age", "group"]).m.unstack()
    out["reduction_model_pct"] = (100 * (1 - mm.mp / mm.ctl)).to_numpy() if not log else np.nan''')
rep(i,'rows.append((ct, a) + C.contrast(res, terms))','rows.append((ct, a) + C.contrast(res, terms))')
rep(i,'out = pd.DataFrame(rows, columns=["ct", "age", "estimate", "se", "p"])','out = pd.DataFrame(rows, columns=["ct", "age", "estimate", "se", "p", "df"])')
i=find_tag('claim:fig3d-csp-reach-frequency-declines')
rep(i,'''        print(col, "MAD", k, "| CSp reductions (%):", c.reduction_pct.round(1).to_dict(),''','''        print(col, "MAD", k, "| CSp reductions (%), per-cell means:", c.reduction_pct.round(1).to_dict(),
              "| model means:", c.reduction_model_pct.round(1).to_dict(),''')

# ---- peri-event
i=find_md("## Peri-event classification")
setsrc(i,'''
## Peri-event classification (fig4d to supp4)

Isolated reaches (no reach in the 2 s before), +-1 s window, 1000 shuffles, two-sided 0.05.
The statistic and the null are those of the IDEAS peri-event workflow, whose source is public
(github.com/inscopix/ideas-neural-circuit-analysis, `analysis/peri_event_workflow.py`, read at
commit 7bb9d811): the mean post-minus-pre difference (pre -1 to 0 s, post 0 to +1 s, both
including the event frame), against 1000 circular shifts of the event train (`cat_i`, main). The
two readings of the claims file are shown as variants, both with event times drawn at random:
(b) post minus pre (`cat_b`) and (a) the mean over the window (`cat_a`). Magnitudes and
variabilities are in the units of the deposited traces, and, as a variant, divided by each
cell's noise SD (`_n`).
''')
i=find_tag('claim:fig4d-fewer-modulated-pyramidal')
setsrc(i, src(i).replace('pe = cells[cells.cat_a.notna()].copy()','''pe = cells[cells.cat_a.notna()].copy()
for c_ in ("mag_a", "mag_b", "var_a", "var_b"):
    pe[c_ + "_n"] = pe[c_] / pe.sn  # in units of the cell's noise SD''').replace(
'for col in ("cat_a", "cat_b") + tuple(f"cat_{r}_s{o}" for r in "ab" for o in C.SEED_OFFSETS[1:]):',
'for col in ("cat_i", "cat_b", "cat_a") + tuple(f"cat_{r}_s{o}" for r in "iab" for o in C.SEED_OFFSETS[1:]):').replace(
'print(nonmod_table(pe).to_string())','print(nonmod_table(pe, "cat_i").to_string())').replace(
'''print("per mouse % non-modulated (reading a):")
print(pe.groupby(["group", "mouse", "age"]).cat_a.apply(lambda c: round(100 * (c == 0).mean(), 1)).unstack())
print("per mouse % non-modulated (reading b):")
print(pe.groupby(["group", "mouse", "age"]).cat_b.apply(lambda c: round(100 * (c == 0).mean(), 1)).unstack())''','''print("per mouse % non-modulated (IDEAS):")
print(pe.groupby(["group", "mouse", "age"]).cat_i.apply(lambda c: round(100 * (c == 0).mean(), 1)).unstack())
print("agreement of IDEAS categories with reading (b):", round((pe.cat_i == pe.cat_b).mean(), 3), "| with (a):", round((pe.cat_i == pe.cat_a).mean(), 3))''').replace(
'print("CSp cohort only, reading a:", nonmod_table(pe[pe.cohort == "CSp"]).pct_non.round(1).unstack().to_dict())',
'print("CSp cohort only, IDEAS:", nonmod_table(pe[pe.cohort == "CSp"], "cat_i").pct_non.round(1).unstack().to_dict())\nprint("CSp cohort only, reading a:", nonmod_table(pe[pe.cohort == "CSp"]).pct_non.round(1).unstack().to_dict())'))
MAGS='(("cat_i", "mag_a"), ("cat_i", "mag_b"), ("cat_i", "mag_a_n"), ("cat_b", "mag_a"), ("cat_a", "mag_a"))'
VARS='(("cat_i", "var_a"), ("cat_i", "var_b"), ("cat_i", "var_a_n"), ("cat_b", "var_a"), ("cat_a", "var_a"))'
for tag in ('claim:fig4e-up-modulation-magnitude','claim:fig4f-down-modulation-magnitude','claim:supp4-csp-modulation-magnitude-ns'):
    i=find_tag(tag); rep(i,'(("cat_b", "mag_a"), ("cat_b", "mag_b"), ("cat_a", "mag_a"))',MAGS)
for tag in ('claim:fig4g-up-variability','claim:fig4h-down-variability','claim:supp4-csp-variability-not-robust'):
    i=find_tag(tag); rep(i,'(("cat_b", "var_a"), ("cat_b", "var_b"), ("cat_a", "var_a"))',VARS)
i=find_tag('claim:fig4l-csp-fewer-modulated')
rep(i,'for col in ("cat_a", "cat_b"):','for col in ("cat_i", "cat_b", "cat_a"):')
rep(i,'print(nonmod_table(csp).to_string())','print(nonmod_table(csp, "cat_i").to_string())')
i=find_tag('claim:fig6-seven-functional-clusters')
rep(i,'cl = cl.merge(pe[["age", "mouse", "cell", "group", "cat_a", "cat_b", "ct"]], on=["age", "mouse", "cell"])','cl = cl.merge(pe[["age", "mouse", "cell", "group", "cat_i", "cat_a", "cat_b", "ct"]], on=["age", "mouse", "cell"])')
i=find_tag('claim:supp5e-cluster-modulation-overlap')
rep(i,'for cat_col in ("cat_b", "cat_a"):','for cat_col in ("cat_i", "cat_b", "cat_a"):')

# ---- logistic
i=find_md("## Logistic regression")
setsrc(i,'''
## Logistic regression (fig7a, fig7b, supp6a, fig7c)

Per session: isolated-reach segments against the same number of random non-overlapping 2-s
segments without reaching, drawn (a) in non-reach epochs, (b) anywhere else. In both, a
non-reach segment may not overlap the 2-s window of any reach, isolated or not ("periods
without reaching"). Sessions with fewer than 5 isolated reaches are left out; the mouse
exclusion variant also leaves out every session of a mouse that has such a session.
''')
i=find_tag('claim:fig7a-reach-decoding-accurate')
rep(i,'''print("sessions with no non-reach segments to match (reading a):",
      sorted(f"{k[0]}w_{k[1]}" for k, r in results.items() if r.get("logit", {}).get(("a", 0), 1) is None))''','''print("sessions with no reach file in any version:", sorted(S.index[S.reach_src == "none"]))
for reading in ("a", "b"):
    drop = [(f"{k[0]}w_{k[1]}", r["n_isolated"], r["n_segments_available"].get(reading))
            for k, r in results.items() if r.get("logit", {}).get((reading, 0), 1) is None]
    print(f"reading {reading}: sessions dropped for too few non-reach segments (session, isolated reaches, segments available):", sorted(drop))''')
i=find_tag('claim:fig7b-more-pcs-for-85-percent')
rep(i,'est, se, p = C.contrast(add, ["C(group)[T.mp]"])','est, se, p, dfg = C.contrast(add, ["C(group)[T.mp]"])')
rep(i,'''{est:.2f} percentage points, p = {p:.4g}")''','''{est:.2f} percentage points, df {dfg:.1f}, p = {p:.4g}")''')

# fig7c new cells after supp6a conclusion
i=find_tag('claim:supp6a-weight-variability-no-difference')
cells.insert(i+2, md('''
## fig7c-cluster-weights-diverge

> The contributions of the functional clusters to reach decoding diverged between MitoPark and
> control mice, particularly at 18 and 20 weeks.

The paper fits, per age and cluster, an mgcv GAMM `w ~ group + s(Time) + s(Time, by = ordered
group)` with a random intercept for mouse and AR1 residuals (Figure7_CoefficientCurvesAnalysis.R).
R is not available here. The substitute is the same model with the smooths as cubic regression
splines of 6 df (patsy `cr`, unpenalised) and no AR1 term, fitted as a linear mixed model with a
random intercept for mouse; the group term (the time-averaged difference) is tested with
Satterthwaite df, which rest on the number of mice. Pointwise 95% bands of the difference curve
are from the fixed-effect covariance. Ignoring the AR1 structure narrows the pointwise bands.
Weights: fold-averaged absolute weights averaged over the cells of a cluster, (a) divided by their
maximum per session and cluster, (b) raw; non-reach reading (b) of the segments, (a) as a variant.
'''))
cells.insert(i+3, code('''
import patsy
tt40 = -1 + np.arange(2 * C.WIN) / C.FS
def cluster_curves(reading):
    rows = []
    for k, r in results.items():
        v = r.get("logit", {}).get((reading, 0))
        if not v:
            continue
        W = v["weights"].mean(0)  # cells x 40, averaged over folds
        labs = np.array([lab_of.get((k[0], k[1], j), 0) for j in range(W.shape[0])])
        for c in range(1, 8):
            if (labs == c).any():
                w = W[labs == c].mean(0)
                for norm, ww in (("a", w / w.max()), ("b", w)):
                    rows += [dict(mouse=k[1], age=k[0], group=mice.loc[k[1], "grp"], cluster=c, norm=norm, time=t_, w=x_)
                             for t_, x_ in zip(tt40, ww)]
    return pd.DataFrame(rows)

def gam_test(d):
    res = C.lmm(d, "w", "C(group) + cr(time, df=6) + C(group):cr(time, df=6)", nested=False)
    _, _, p, _ = C.contrast(res, ["C(group)[T.mp]"])
    new = pd.DataFrame({"time": np.r_[tt40, tt40], "group": ["mp"] * 40 + ["ctl"] * 40})
    X = patsy.build_design_matrices([res.design_info], new, return_type="dataframe")[0].to_numpy()
    L = X[:40] - X[40:]
    diff = L @ res.fe_params.to_numpy()
    se = np.sqrt(np.einsum("ij,jk,ik->i", L, res.cov_params().to_numpy(), L))
    return p, diff, bool((np.abs(diff) > 1.96 * se).any()), int((np.abs(diff) > 1.96 * se).sum())

for reading in ("b", "a"):
    cc = cluster_curves(reading)
    out = []
    for (norm, a, c), d in cc.groupby(["norm", "age", "cluster"]):
        if d.groupby("group").mouse.nunique().min() < 2:
            continue
        p, diff, band, nb = gam_test(d)
        out.append(dict(norm=norm, age=a, cluster=c, n_ctl=d[d.group == "ctl"].mouse.nunique(), n_mp=d[d.group == "mp"].mouse.nunique(),
                        p_group=p, band_excludes_0=band, n_timepoints=nb, mean_diff=diff.mean()))
    out = pd.DataFrame(out)
    print(f"non-reach reading {reading}")
    for norm in ("a", "b"):
        o = out[out.norm == norm]
        for rule, col in (("(i) group p < 0.05", o.p_group < 0.05), ("(ii) band excludes 0", o.band_excludes_0)):
            div = o[col].groupby(o.age).apply(lambda s: sorted(o.loc[s.index[s], "cluster"].tolist()))
            n = {a: len(div.get(a, [])) for a in C.AGES}
            ok = (n[18] + n[20] > n[14] + n[16]) and n[18] >= 1 and n[20] >= 1
            print(f"  weights ({norm}), {rule}: diverging clusters by age {div.to_dict()} | 18+20: {n[18] + n[20]}, 14+16: {n[14] + n[16]} | criterion met: {ok}")
        if reading == "b" and norm == "a":
            print(o.round(4).to_string())
''', tags=['claim:fig7c-cluster-weights-diverge']))

# supp3 new cells after supp2dg conclusion
i=find_tag('claim:supp2dg-subtype-auc-unchanged')
cells.insert(i+2, md('''
## supp3-pairwise-correlation-unchanged

> The distribution of pairwise Pearson correlations between CSp neurons, and between IT neurons,
> did not differ between MitoPark and control mice in reach or non-reach epochs at any age.

Correlations as 01_Compute_Correlations.R computes them: every pair of tdTomato-labelled cells
of a session, raw traces, in the longest reach epoch and the longest non-reach epoch. The paper's
quantile additive mixed models (R qgam, not available here) are replaced by a two-stage
substitute: the tau-quantile of each session's correlations (tau 0.1, 0.25, 0.5, 0.75, 0.9),
then q ~ group * age + log(length) + (1 | mouse), with age contrasts and Satterthwaite df. The
period length enters linearly on the log scale, not as a smooth, and the random effects for each
cell of a pair are not modelled. 20 tests per panel; (a) uncorrected, (b) BH across the 20.
'''))
cells.insert(i+3, code('''
cr_rows = []
for k, r in results.items():
    for ep_, v in r.get("corr", {}).items():
        x = v["r"][np.isfinite(v["r"])]
        if len(x) < 3:
            continue
        cr_rows.append(dict(mouse=k[1], age=k[0], group=mice.loc[k[1], "grp"], ct=mice.loc[k[1], "celltype"], epoch=ep_,
                            n_pairs=len(x), loglen=np.log(v["length"]), **{f"q{tau}": np.quantile(x, tau) for tau in (0.1, 0.25, 0.5, 0.75, 0.9)}))
crq = pd.DataFrame(cr_rows)
print("sessions with at least 3 pairs:", crq.groupby(["ct", "epoch", "group"]).size().unstack().to_dict())
print("median correlation by panel, group and age:")
print(crq.groupby(["ct", "epoch", "group", "age"])["q0.5"].mean().unstack().round(3))
sig_a, sig_b = {}, {}
for (ct, ep_), d in crq.groupby(["ct", "epoch"]):
    tests = []
    for tau in (0.1, 0.25, 0.5, 0.75, 0.9):
        res = C.lmm(d.rename(columns={f"q{tau}": "q"}), "q", "C(group) * C(age) + loglen", nested=False)
        ac = C.age_contrasts(res, "group", "mp")
        tests += [dict(tau=tau, age=a, estimate=e, p=p_, df=df_) for a, e, p_, df_ in zip(ac.age, ac.estimate, ac.p, ac.df)]
    tests = pd.DataFrame(tests)
    tests["p_bh20"] = C.bh(tests.p)
    sig_a[(ct, ep_)] = tests[tests.p < 0.05][["tau", "age", "estimate", "p"]].round(4).values.tolist()
    sig_b[(ct, ep_)] = int((tests.p_bh20 < 0.05).sum())
    print(f"{ct}, {ep_}: smallest p {tests.p.min():.4f}, smallest BH p {tests.p_bh20.min():.4f}; uncorrected p < 0.05 [tau, age, estimate, p]: {sig_a[(ct, ep_)]}")
print("tests significant under (b), per panel:", sig_b)
''', tags=['claim:supp3-pairwise-correlation-unchanged']))

# fig5: Source Data registration (variant)
i=find_md("## fig6-seven-functional-clusters")
cells.insert(i, md('''
## fig5-stable-csp-fraction and fig5-fleiss-kappa (blocked)

The cross-session registration is not in DANDI or in the deposit's data files. The Source
Data's sheets Fig5.C and Fig5.D list the paper's tracked CSp cells by cell name per session,
with the paper's categories. The cell below prints their header and, as a variant that does
not decide the outcome, puts this attempt's own IDEAS categories on the paper's tracked cells.
'''))
cells.insert(i+1, code('''
def fleiss(M):
    """Fleiss kappa of a cells x raters matrix of categories -1, 0, 1 (complete cases)."""
    n = M.shape[1]
    cnt = np.stack([(M == c).sum(1) for c in (-1, 0, 1)], 1)
    P = ((cnt * (cnt - 1)).sum(1) / (n * (n - 1))).mean()
    pj = cnt.sum(0) / cnt.sum()
    Pe = (pj ** 2).sum()
    return (P - Pe) / (1 - Pe)
sd = pd.ExcelFile(C._open("Source data of main figures.xlsx"))
names_acc = {k: list(cl_.Name.str.strip()[cl_.Status.astype(str).str.strip().to_numpy() == "accepted"]) for k, cl_ in cell_lists.items()}
cat_of = {(r.age, r.mouse, names_acc[(r.age, r.mouse)][r.cell]): r.cat_i for r in pe.itertuples()}
for sheet in ("Fig5.C", "Fig5.D"):
    x = pd.read_excel(sd, sheet_name=sheet, header=None)
    print(sheet, "header rows:", x.iloc[0, :9].tolist(), x.iloc[1, :9].tolist())
    tr_ = x.iloc[2:, :9].dropna(subset=[0])
    paper, mine = [], []
    for _, row in tr_.iterrows():
        m = str(row[0]).strip().lower()
        p_, q_ = [], []
        for j, a in enumerate(C.AGES):
            nm, cat = row[1 + 2 * j], row[2 + 2 * j]
            p_.append(np.nan if pd.isna(cat) else float(cat))
            q_.append(np.nan if pd.isna(nm) else cat_of.get((a, m, str(nm).strip()), np.nan))
        paper.append(p_), mine.append(q_)
    paper, mine = np.array(paper), np.array(mine, float)
    def stable(M, c):
        return int(((M == c).sum(1) >= 3).sum())
    found = np.isfinite(mine) == np.isfinite(paper)
    print(f"  tracked cells {len(paper)}; cell names found with a category here: {int(np.isfinite(mine).sum())} of {int(np.isfinite(paper).sum())} entries")
    print(f"  agreement of this attempt's categories with the paper's: {np.nanmean((mine == paper)[np.isfinite(mine) & np.isfinite(paper)]):.3f}")
    for lab, M in (("paper", paper), ("this attempt", mine)):
        comp = M[np.isfinite(M).all(1)]
        print(f"  {lab}: up in >= 3 ages {stable(M, 1)} ({100 * stable(M, 1) / len(M):.1f}%), down {stable(M, -1)} ({100 * stable(M, -1) / len(M):.1f}%); "
              f"Fleiss kappa, complete cases ({len(comp)} cells): {fleiss(comp):.3f}")
'''))

# final cell
i=len(cells)-1
rep(i,'print("mixed models refitted without the mouse:age term:", C.LMM_FALLBACKS)','print("mixed models with a variance component at zero (singular fits, kept):", len(C.SINGULAR))\nfor s_ in sorted(set(C.SINGULAR)):\n    print("  ", s_, "x", C.SINGULAR.count(s_))')
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
print("ok", len(cells))
PYEOF
python $TMPDIR/ed/edit1.py
```

```
ok 86
```

**Agent calls Bash**

```bash
sed -i 's/cr(time, df=6)/cr(time, df=6, constraints=\\"center\\")/g' reproduce_chehade_2026.ipynb && grep -c 'constraints=\\"center\\"' reproduce_chehade_2026.ipynb
cat > $TMPDIR/dev2.py <<'EOF'
import json, pickle, os, sys, time, io, contextlib
os.environ.update(OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")
nb=json.load(open('reproduce_chehade_2026.ipynb'))
cells=nb['cells']
src=lambda i: ''.join(cells[i]['source'])
g={}
exec(src(1), g)
g.update(pickle.load(open(os.environ['TMPDIR']+'/state.pkl','rb')))
start=[i for i,c in enumerate(cells) if src(i).startswith('# Scale of the deposited')][0]
only = sys.argv[1:] 
for i in range(start, len(cells)):
    c=cells[i]
    if c['cell_type']!='code': continue
    tags=c['metadata'].get('tags') or []
    if src(i).startswith('rows = []\nfor k, r in results.items():\n    c = r["cells"]'): continue
    if only and not any(o in ' '.join(tags)+src(i)[:60] for o in only) and not src(i).startswith(('def clean','def subtype_test','def mag_test','def var_test')): continue
    t=time.time()
    print(f"######## cell {i} {tags}")
    exec(src(i), g)
    print(f"[{time.time()-t:.0f} s]")
pickle.dump({k:v for k,v in g.items() if k in ('pe','cl','lg','lab_of')}, open(os.environ['TMPDIR']+'/state2.pkl','wb'))
EOF
date -u
```

```
1
Sun Dec 13 01:42:43 UTC 2026
```

**Agent calls Bash**

```bash
time PYTHONPATH=. executed/chehade-2026/.venv/bin/python -W ignore $TMPDIR/dev2.py > $TMPDIR/dev2.out 2>&1; tail -5 $TMPDIR/dev2.out; grep -n "########\|^\[" $TMPDIR/dev2.out | tr '\n' ' '
```

```
real	2m57.047s
user	2m7.422s
sys	0m6.726s
    ~~~~^^^^^^^^^^^
  File "<string>", line 20
    res = C.lmm(d, "w", "C(group) + cr(time, df=6, constraints="center") + C(group):cr(time, df=6, constraints="center")", nested=False)
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
SyntaxError: invalid syntax. Perhaps you forgot a comma?
3:######## cell 17 [] 16:[0 s] 17:######## cell 21 ['claim:fig1-14wk-similar', 'claim:fig1-reaching-declines'] 35:[0 s] 36:######## cell 24 ['claim:fig2jk-rusboost-decodes-reaches'] 114:[0 s] 115:######## cell 27 ['claim:fig2m-reach-epoch-duration'] 161:[0 s] 162:######## cell 30 [] 163:[0 s] 164:######## cell 31 ['claim:fig2n-nonreach-event-frequency'] 246:[3 s] 247:######## cell 33 ['claim:fig2o-reach-event-frequency'] 292:[4 s] 293:######## cell 35 ['claim:supp2bc-event-auc-unchanged'] 322:[1 s] 323:######## cell 37 ['claim:fig3cg-nonreach-subtypes-unchanged'] 348:[1 s] 349:######## cell 39 ['claim:fig3d-csp-reach-frequency-declines'] 365:[1 s] 366:######## cell 41 ['claim:fig3h-it-reach-frequency-unchanged'] 373:[0 s] 374:######## cell 43 ['claim:supp2dg-subtype-auc-unchanged'] 383:[1 s] 384:######## cell 46 ['claim:supp3-pairwise-correlation-unchanged'] 402:[1 s] 403:######## cell 48 ['claim:fig4d-fewer-modulated-pyramidal'] 465:[0 s] 466:######## cell 50 ['claim:fig4e-up-modulation-magnitude'] 497:[1 s] 498:######## cell 52 ['claim:fig4f-down-modulation-magnitude'] 529:[1 s] 530:######## cell 54 ['claim:fig4g-up-variability'] 561:[1 s] 562:######## cell 56 ['claim:fig4h-down-variability'] 593:[1 s] 594:######## cell 58 ['claim:fig4l-csp-fewer-modulated'] 634:[0 s] 635:######## cell 60 ['claim:supp4-csp-modulation-magnitude-ns'] 696:[1 s] 697:######## cell 62 ['claim:supp4-csp-variability-not-robust'] 763:[1 s] 764:######## cell 65 [] 775:[23 s] 776:######## cell 67 ['claim:fig6-seven-functional-clusters'] 792:[132 s] 793:######## cell 69 ['claim:supp5e-cluster-modulation-overlap'] 851:[0 s] 852:######## cell 71 [
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i "s/constraints=\\\\\"center\\\\\"/constraints='center'/g" reproduce_chehade_2026.ipynb && grep -o "cr(time[^)]*)" reproduce_chehade_2026.ipynb | sort | uniq -c; sed -n 1,400p $TMPDIR/dev2.out
```

```
<persisted-output>
Output too large (30.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/aa17d150-4f41-4e68-8196-8e9f0ff70953/tool-results/boxowlb06.txt

Preview (first 2KB):
      2 cr(time, df=6, constraints='center')
DANDI 002042 0.261028.2212 | Zenodo records 20213678 24798336
{'peri': 1789591546, 'rus': 797847523, 'log': 3178930795} 1759177125
######## cell 17 []
                  median                     noise_sd                    
                  median    min    max count   median    min    max count
cohort group year                                                        
CSp    ctl   2023  0.195 -0.064  0.428    10    0.990  0.986  0.997    10
             2024  0.245 -0.039  0.471     4    0.991  0.987  0.998     4
             2025  0.474  0.263  0.630     9    0.988  0.980  0.994     9
       mp    2023  0.076 -0.067  0.351    10    0.990  0.981  1.002    10
             2024  0.054  0.017  0.159     4    0.994  0.993  0.995     4
             2025  0.470 -0.219  0.889    10    0.985  0.973  0.988    10
IT     ctl   2023  0.006 -0.241  1.798    28    0.993  0.963  1.003    28
       mp    2023 -0.090 -0.427  0.385    21    0.992  0.968  1.001    21
per-cell noise SD over all cells: quantiles 1, 50, 99%: [0.801 0.99  1.036]
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 30,250p $TMPDIR/dev2.out
```

```
age  estimate       se       p       df    p_bh  ratio_mp_ctl  n_ctl  n_mp
0   14  -91.5278  76.8951  0.2427  31.8009  0.3237        0.6270      5     7
1   16  -26.8109  73.6846  0.7186  28.9985  0.7186        0.9351      6     7
2   18 -137.7732  76.1703  0.0804  30.4661  0.1833        0.2237      6     6
3   20 -158.0830  91.2701  0.0916  36.8176  0.1833        0.2686      6     3
[0 s]
######## cell 24 ['claim:fig2jk-rusboost-decodes-reaches']
sessions with a RUSBoost fit: 94 of 103
            real   shuf  shuf_rows
group age                         
ctl   14   0.352  0.073      0.070
      16   0.353  0.060      0.061
      18   0.409  0.072      0.074
      20   0.349  0.085      0.084
mp    14   0.296  0.058      0.052
      16   0.308  0.043      0.048
      18   0.204  0.016      0.016
      20   0.210  0.026      0.027

shuffle = shuf: real minus shuffled F1 (estimate is shuffled minus real)
[... 201 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 250,420p $TMPDIR/dev2.out
```

```
reduction (%), per-cell means: {14: 10.9, 16: 2.5, 18: 18.5, 20: 20.4} | within tolerance: 1 of 4
  reduction (%), model means (group x age): {14: 7.2, 16: 0.0, 18: 18.9, 20: 21.6} | within tolerance: 1 of 4
  reduction (%), model means (additive): {14: 11.3, 16: 11.2, 18: 11.7, 20: 11.8} | within tolerance: 0 of 4
  age contrasts (MitoPark minus control) [age, estimate, p, df, BH p]: [[14.0, -0.2243, 0.4789, 71.4302, 0.6386], [16.0, -0.0003, 0.9992, 65.4829, 0.9992], [18.0, -0.5968, 0.0627, 66.5997, 0.1254], [20.0, -0.6801, 0.0378, 70.0902, 0.1254]]
freq_reach_noise MAD cut-off 2.5
  cells 11063 (outliers dropped 499); interaction F = 2.36, ddf 68.1, p = 0.07879; group effect (additive model) -0.345 events/min, df 26.7, p = 0.1225; group effect holds by the criterion: False
  reduction (%), per-cell means: {14: 11.2, 16: -0.2, 18: 20.4, 20: 20.2} | within tolerance: 1 of 4
  reduction (%), model means (group x age): {14: 7.0, 16: -2.8, 18: 21.5, 20: 21.4} | within tolerance: 1 of 4
  reduction (%), model means (additive): {14: 11.2, 16: 11.0, 18: 11.7, 20: 11.6} | within tolerance: 0 of 4
  age contrasts (MitoPark minus control) [age, estimate, p, df, BH p]: [[14.0, -0.2101, 0.4898, 73.9058, 0.6531], [16.0, 0.0822, 0.7817, 67.9055, 0.7817], [18.0, -0.6659, 0.0313, 68.7923, 0.0718], [20.0, -0.6602, 0.0359, 72.2422, 0.0718]]
freq_reach_noise MAD cut-off 3.5
  cells 11320 (outliers dropped 242); interaction F = 1.82, ddf 67.4, p = 0.151; group effect (additive model) -0.390 events/min, df 26.1, p = 0.1122; group effect holds by the criterion: False
  reduction (%), per-cell means: {14: 12.3, 16: 2.8, 18: 18.3, 20: 21.6} | within tolerance: 1 of 4
  reduction (%), model means (group x age): {14: 9.1, 16: -0.3, 18: 19.4, 20: 22.6} | within tolerance: 2 of 4
  reduction (%), model means (additive): {14: 12.0, 16: 11.9, 18: 12.5, 20: 12.6} | within tolerance: 0 of 4
  age contrasts (MitoPark minus control) [age, estimate, p, df, BH p]: [[14.0, -0.2888, 0.3759, 69.9001, 0.
[... 155 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,800p $TMPDIR/dev2.out | grep -v "^ncb\|^      ncb\|^ctl   ncb\|^mp    ncb" | head -330
```

```
up  down   non    pct_non
age group                            
14  ctl    195   297   733  59.836735
    mp     123   120   836  77.479147
16  ctl    204   295   895  64.203730
    mp     156   167  1142  77.952218
18  ctl    289   442   973  57.100939
    mp      98    83  1213  87.015782
20  ctl    301   372   965  58.913309
    mp     120   123  1104  81.959911
per mouse % non-modulated (IDEAS):
age              14    16    18    20
group mouse                          
agreement of IDEAS categories with reading (b): 0.973 | with (a): 0.585
CSp cohort only, IDEAS: {'ctl': {14: 50.8, 16: 62.6, 18: 57.5, 20: 57.6}, 'mp': {14: 75.4, 16: 74.7, 18: 86.5, 20: 85.7}}
CSp cohort only, reading a: {'ctl': {14: 60.7, 16: 66.1, 18: 63.6, 20: 66.1}, 'mp': {14: 61.3, 16: 70.3, 18: 68.5, 20: 75.2}}
CSp cohort only, reading b: {'ctl': {14: 52.3, 16: 63.0, 18: 58.3, 20: 58.1}, 'mp': {14: 76.6, 16: 75.4, 18: 86.6, 20: 86.5}}
[0 s]
######## cell 50 ['claim:fig4e-up-modulation-magnitude']
cat_i mag_a up-modulated, log(magnitude):
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 800,1100p $TMPDIR/dev2.out | grep -v "^ncb\|^      ncb\|^ctl   ncb\|^mp    ncb"
```

```
4          0    60  433
      5          2     3  575
      6          0   544  762
      7          0   785  553
mp    1          0     2  426
      2        228     0  597
      3        268     0  665
      4          0    22  487
      5          1     0  478
      6          0   149  829
      7          0   320  813
  ctl | (a) share of up cells in clusters 2+3: 1.00, of down cells in 1+6+7: 0.96 | (b) up most frequent in 2 and 3: True , down in 1, 6, 7: True | every cluster has non-modulated cells: True
  mp | (a) share of up cells in clusters 2+3: 1.00, of down cells in 1+6+7: 0.96 | (b) up most frequent in 2 and 3: True , down in 1, 6, 7: True | every cluster has non-modulated cells: True
categories cat_b
                up  down  non
group cluster                
ctl   1          0    11  316
      2        548     0  451
      3        417     0  501
      4          0    55  438
[... 166 more lines not kept]
```

**Agent calls Bash**

```bash
grep -o "cr(time[^)]*)" reproduce_chehade_2026.ipynb | head -2; time PYTHONPATH=. executed/chehade-2026/.venv/bin/python -W ignore $TMPDIR/dev2.py > $TMPDIR/dev2.out 2>&1; sed -n '/cell 83/,$p' $TMPDIR/dev2.out
```

```
cr(time, df=6, constraints='center')
cr(time, df=6, constraints='center')

real	2m59.813s
user	2m11.741s
sys	0m6.688s
######## cell 83 ['claim:fig7c-cluster-weights-diverge']
non-reach reading b
  weights (a), (i) group p < 0.05: diverging clusters by age {'norm': {}, 'age': {}, 'cluster': {}, 'n_ctl': {}, 'n_mp': {}, 'p_group': {}, 'band_excludes_0': {}, 'n_timepoints': {}, 'mean_diff': {}} | 18+20: 0, 14+16: 0 | criterion met: False
Traceback (most recent call last):
  File "/tmp/claude-1001/dev2.py", line 19, in <module>
    exec(src(i), g)
    ~~~~^^^^^^^^^^^
  File "<string>", line 43, in <module>
  File "executed/chehade-2026/.venv/lib/python3.13/site-packages/pandas/core/groupby/groupby.py", line 1420, in apply
    return self._python_apply_general(f, self._obj_with_exclusions)
           ~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "executed/chehade-2026/.venv/lib/python3.13/site-packages/pandas/core/groupby/groupby.py", line 1452, in _python_apply_general
    values, mutated = self._grouper.apply_groupwise(f, data)
                      ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
p='reproduce_chehade_2026.ipynb'
nb=json.load(open(p))
for c in nb['cells']:
    s=''.join(c['source'])
    if 'def gam_test' in s:
        a='''            div = o[col].groupby(o.age).apply(lambda s: sorted(o.loc[s.index[s], "cluster"].tolist()))
            n = {a: len(div.get(a, [])) for a in C.AGES}'''
        b='''            div = {a: sorted(o.cluster[(o.age == a) & col].tolist()) for a in C.AGES}
            n = {a: len(v) for a, v in div.items()}'''
        assert a in s
        s=s.replace(a,b).replace('diverging clusters by age {div.to_dict()}','diverging clusters by age {div}')
        c['source']=s.splitlines(keepends=True)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
EOF
time PYTHONPATH=. executed/chehade-2026/.venv/bin/python -W ignore $TMPDIR/dev2.py > $TMPDIR/dev2.out 2>&1; sed -n '/cell 83/,$p' $TMPDIR/dev2.out; date -u
```

```
real	2m49.513s
user	2m15.759s
sys	0m6.660s
######## cell 83 ['claim:fig7c-cluster-weights-diverge']
non-reach reading b
  weights (a), (i) group p < 0.05: diverging clusters by age {14: [], 16: [], 18: [], 20: []} | 18+20: 0, 14+16: 0 | criterion met: False
  weights (a), (ii) band excludes 0: diverging clusters by age {14: [3, 7], 16: [3, 4, 5], 18: [1, 2, 5, 7], 20: [2, 5, 6]} | 18+20: 7, 14+16: 5 | criterion met: True
   norm  age  cluster  n_ctl  n_mp  p_group  band_excludes_0  n_timepoints  mean_diff
0     a   14        1     10    12   0.8800            False             0     0.0072
1     a   14        2     10    12   0.4664            False             0    -0.0293
2     a   14        3      9    13   0.1358             True            13    -0.0652
3     a   14        4     10    12   0.8491            False             0    -0.0120
4     a   14        5     10    12   0.5009            False             0    -0.0292
5     a   14        6     10    13   0.5595            False             0    -0.0241
6     a   14        7     10    13   0.2403             True             7    -0.0426
7     a   16        1     12    12   0.2561            False             0     0.0675
8     a   16        2     13    12   0.2848            False             0     0.0523
9     a   16        3     13    12   0.1584             True             7     0.0822
10    a   16        4     12    12   0.5901             True             1     0.0281
11    a   16        5     13    12   0.3994             True             2     0.0436
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd  && grep -l "^verifications:" attempts/*.yaml | head -3; f=$(grep -l "^verifications:" attempts/*.yaml | head -1); sed -n '/^verifications:/,$p' $f | head -60; ls schemas 2>/dev/null | head; grep -rn "verifications" schemas/*attempt* 2>/dev/null | head -3
```

```
attempts/adams-2017-01.yaml
attempts/alasfour-2024-01.yaml
attempts/allen-2026-01.yaml
verifications:
- date: '2026-12-03'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 1. The first executed notebook with the conclusion cells and the summary removed, the
    helper module tappy.py and the claims file, with the paper's full text. The verifier re-ran parts of
    the analysis (evaluate and welch_anova on pure-noise features, a hand-written Welch ANOVA, synthetic
    separable data) and checked the nqmitcsxpd file list. It had no attempt record. Its report is
    transcripts/adams-2017/verifier-1-report.md.
  results:
  - claim: table3-all-participants
    agrees: true
    outcome: reproduced
    reason: Cell 16 gives 217 participants, 162 PD, 55 non-PD; Mild 64, Medium 70, Severe 24. All are
      within tolerance (Mild 64 against 68 +/- 6.8).
    response: No change.
  - claim: table3-analysis-subset
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
s=json.load(open('schemas/attempt.schema.json'))
v=s['properties']['verifications']
print(json.dumps(v,indent=1)[:3500])
EOF
```

```
{
 "type": "array",
 "items": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "date",
   "kind",
   "by",
   "results"
  ],
  "properties": {
   "date": {
    "type": "string",
    "format": "date"
   },
   "kind": {
    "enum": [
     "agent",
     "person",
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cd claims && python - <<'EOF'
import yaml
c=yaml.safe_load(open('chehade-2026.yaml'))
for cl in c['claims']:
    if cl['id'] in ('fig4e-up-modulation-magnitude','fig4h-down-variability','supp4-csp-modulation-magnitude-ns','supp4-csp-variability-not-robust','supp6a-weight-variability-no-difference','fig7b-more-pcs-for-85-percent'):
        print(cl['id'], '::', cl['criterion']); print('-----')
EOF
```

```
fig4e-up-modulation-magnitude :: Up-modulated cells from fig4d; magnitude as in the opening comment (reading (a) main, (b) variant). log(magnitude) ~ group * age + (1 | mouse/age), age contrasts with Kenward-Roger df, BH across ages (Methods, Peri-event Analysis; linear_mixed_models.qmd, Figure 4E). Reproduced when MitoPark magnitude is significantly greater (adjusted p < 0.05) at 18 and 20 weeks; the 14- and 16-week contrasts are reported (Source Data Table, adjusted p = 0.26 and 0.33).
-----
fig4h-down-variability :: As fig4g-up-variability on the down-modulated cells (linear_mixed_models.qmd, Figure 4H). Reproduced when MitoPark variability is significantly greater at 16 and 18 weeks; the other ages are reported (Source Data Table, adjusted p = 0.4 and 0.32 at 14 and 20 weeks).
-----
supp4-csp-modulation-magnitude-ns :: A claim of absence, judged on the paper's test. Up- and down-modulated CSp cells from fig4l, magnitude as in fig4e and fig4f; log(magnitude) and -log(-magnitude) ~ group * age + (1 | mouse/age), age contrasts with Kenward-Roger df, BH across ages (Supp. Fig. 4 legend; linear_mixed_models.qmd, Figures 4M and 4N, which use the Supp. Fig. 4 data). Reproduced when no contrast in either panel has adjusted p < 0.05; not reproduced when any does. The direction of the MitoPark minus control difference at each age is reported (the trend).
-----
supp4-csp-variability-not-robust :: Variability as in fig4g; log(SD) ~ group * age + (1 | mouse/age), age contrasts with Kenward-Roger df, BH across ages (Supp. Fig. 4 legend; linear_mixed_models.qmd, Figures 4O and 4P). "No robust alterations" can be read as (a) no significant contrast in either panel or (b) at most one significant age in total, with no age significant in both panels. The Source Data Table gives one significant contrast, 18 weeks down-modulated (adjusted p = 0.005), so the paper's own numbers fit (b) only. Reproduced under (b), and the result under (a) is reported.
-----
fig7b-more-pcs-for-85-perce
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd ../entries/chehade-2026 && python - <<'EOF'
import json
nb=json.load(open('reproduce_chehade_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if c['cell_type']=='markdown' and s.startswith('**Result'):
        print(i, s[:3000]); print()
EOF
```

```
22 **Result: blocked.** The success rate needs every reach with its outcome, which no deposit holds. In the CSp cohort the mean number of reaches at 14 weeks is 271.8 (control) and 170.4 (MitoPark), from record 20213678; this is not the paper's test.

25 **Result: reproduced.** Real F1 exceeds the per-cell shuffled F1 at all 8 group and age contrasts (BH p < 0.05 at each): mean real F1 0.35 to 0.41 (control) and 0.20 to 0.31 (MitoPark) against shuffled 0.02 to 0.09. The code's row shuffle gives the same, and every one of the 94 sessions with a fit has real above shuffled. MitoPark F1 is lower than the paper's 0.38 to 0.45. Only the claim's seed was run.

28 **Result: reproduced.** Mean reach-epoch duration is significantly shorter in MitoPark mice at 16, 18 and 20 weeks (BH p 0.00012, < 0.00001, < 0.00001; 14 weeks p = 0.11), and the MitoPark to control ratio falls from 0.51 at 14 weeks to 0.13 at 20 weeks. The total duration and the CSp cohort alone give the same pattern.

32 **Result: not reproduced.** With the noise SD the group effect is p = 0.091 and the reductions are 11.4, 6.0, 11.7 and 17.7% (one within tolerance, 14 weeks); with the SD of the baseline-subtracted trace the group effect is p = 0.0007 and the reductions are 9.4, 9.5, 6.4 and 15.9% (none within tolerance). Neither reading meets the partial rule (group effect and at least two reductions). MitoPark frequency is lower at every age under both.

34 **Result: not reproduced.** Noise SD: group effect p = 0.15, reductions 10.4, 2.6, 15.5 and 21.3% (none within tolerance). Trace SD: group effect p < 0.0001, reductions 15.8, 9.6, 54.7 and 33.9% (one, 14 weeks, within tolerance). Neither meets the partial rule. The reach minus non-reach difference of reductions (noise SD) is -1.0, -3.4, 3.8 and 3.6 points.

36 **Result: reproduced, under the trace-SD reading.** With the SD of the baseline-subtracted trace no age contrast of log AUC has BH p < 0.05 in either epoch type. With the noise SD one contrast per e
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ed/edit2.py <<'PYEOF'
import json
p='reproduce_chehade_2026.ipynb'
nb=json.load(open(p)); cells=nb['cells']
src=lambda i: ''.join(cells[i]['source'])
def setsrc(i,s): cells[i]['source']=s.strip('\n').splitlines(keepends=True)
def md(s): return {"cell_type":"markdown","metadata":{},"source":s.strip('\n').splitlines(keepends=True)}
def tag_idx(tag):
    return [i for i,c in enumerate(cells) if tag in (c.get('metadata',{}).get('tags') or [])][0]
def set_result(tag, text):
    i=tag_idx(tag)
    j=i+1
    if cells[j]['cell_type']=='markdown' and src(j).startswith('**Result'):
        setsrc(j,text)
    else:
        cells.insert(j, md(text))
# extra print in fig2n
i=tag_idx('claim:fig2n-nonreach-event-frequency')
setsrc(i, src(i)+'''
print("means by group and age (events/min, trace SD, after outliers):")
print(clean(cells, "freq_non_trace").groupby(["group", "age"]).freq_non_trace.mean().unstack(0).round(3))''')
R = {
'claim:fig1-14wk-similar': '''**Result: blocked.** The success rate needs every reach with its outcome, which no deposit holds. The reach-count half can be tested on the CSp cohort only (record 20213678). There the mean number of reaches at 14 weeks is 271.8 (control) and 170.4 (MitoPark), BH p = 0.32. At 18 and 20 weeks MitoPark mice make 22% and 27% of the control count, BH p = 0.18 at both, with 6 and 3 MitoPark mice. Neither result decides the claims, which need both measures in both cohorts.''',
'claim:fig2m-reach-epoch-duration': '''**Result: reproduced.** Mean reach-epoch duration is significantly shorter in MitoPark mice at 16, 18 and 20 weeks (BH p 0.00024, < 0.00001, < 0.00001; 14 weeks p = 0.11), and the MitoPark to control ratio falls from 0.51 at 14 weeks to 0.13 at 20 weeks. The total duration (BH p 0.0018 or less at 16 to 20 weeks) and the CSp cohort alone (BH p 0.042, 0.0005, 0.015) give the same pattern.''',
'claim:fig2n-nonreach-event-frequency': '''**Result: not reproduced.** With the noise SD the interaction is not significant (p = 0.16) and the group effect of the additive model is -0.42 events/min with p = 0.080, so the group effect does not hold; the reductions are 11.8, 6.1, 11.7 and 18.7% from per-cell means (two within tolerance, 14 and 20 weeks) and 7.9, 7.6, 15.0 and 20.7% from the model's means (one). With the SD of the baseline-subtracted trace the group effect holds (p = 0.0024), and the reductions are 9.4, 9.5, 6.4 and 15.9% from per-cell means and 8.8, 8.6, 6.7 and 16.4% from the model's means, none within tolerance. Neither reading meets the partial rule at the 3-MAD cut-off. Two variants would: the trace SD with the 2.5-MAD cut-off (11.3 and 10.4% within tolerance at 14 and 16 weeks), and the additive model's means under the trace SD (9.7 to 10.2% at every age, two within tolerance). MitoPark frequency is lower at every age under both SD readings.''',
'claim:fig2o-reach-event-frequency': '''**Result: not reproduced.** Noise SD: interaction p = 0.18, group effect of the additive model p = 0.13, so the group effect does not hold; reductions 10.9, 2.5, 18.5 and 20.4% (per-cell means) and 7.2, 0.0, 18.9 and 21.6% (model means), one within tolerance in each. Trace SD: the interaction is significant (p = 0.00015), so the group effect is read from the age contrasts, which are significant at 18 and 20 weeks (BH p < 0.0001) and not at 14 and 16 weeks (BH p 0.10 and 0.20); reductions 15.8, 9.6, 54.7 and 33.9% (per-cell) and 13.7, 10.0, 53.8 and 36.8% (model), one within tolerance (14 weeks). Neither reading meets the partial rule under any cut-off. The reach minus non-reach difference of the reductions is -0.9, -3.6, 6.8 and 1.7 points (noise SD) and 6.4, 0.1, 48.3 and 18.0 points (trace SD).''',
'claim:supp2bc-event-auc-unchanged': '''**Result: reproduced, under the trace-SD reading.** With the SD of the baseline-subtracted trace no age contrast of log AUC has BH p < 0.05 in either epoch type (smallest 0.13). With the noise SD one contrast per epoch type is significant: non-reach 20 weeks (BH p = 0.038, MitoPark higher) and reach 18 weeks (BH p = 0.0004, MitoPark lower), which would make the claim not reproduced. The trace-SD reading is adopted because the Methods apply the detection to the denoised traces, whose noise the deconvolution has removed, so the SD available on that trace is the SD of the trace itself.''',
'claim:fig3cg-nonreach-subtypes-unchanged': '''**Result: reproduced.** No CSp or IT contrast in non-reach epochs has BH p < 0.05 under either SD reading or any MAD cut-off (smallest BH p 0.15 with the noise SD and 0.18 with the trace SD at the 3-MAD cut-off). The CSp reductions are 12 to 21% (per-cell means, noise SD), so the means differ without significance.''',
'claim:fig3d-csp-reach-frequency-declines': '''**Result: not reproduced.** With the noise SD the CSp reductions in reach epochs at 16, 18 and 20 weeks are 6.9, 26.9 and 55.3% from per-cell means and 3.8, 28.3 and 59.3% from model means (BH p 0.92, 0.19, 0.0047; 14 weeks 24.9%, BH p 0.31). With the trace SD they are 12.4, 32.8 and -6.2% (BH p 0.40, 0.006, 0.61; 14 weeks BH p 0.026). None is within tolerance of 22, 45 and 88%, and the 18- and 20-week contrasts are not both significant under either reading.''',
'claim:fig3h-it-reach-frequency-unchanged': '''**Result: reproduced.** No IT contrast in reach epochs has BH p < 0.05 under either SD reading and any cut-off (smallest BH p 0.157, noise SD, 2.5-MAD cut-off, 18 weeks).''',
'claim:supp2dg-subtype-auc-unchanged': '''**Result: reproduced.** No cell type and epoch type has significant contrasts at two or more ages: with the noise SD only CSp reach epochs at 18 weeks (BH p = 0.022, MitoPark lower); with the trace SD none.''',
'claim:supp3-pairwise-correlation-unchanged': '''**Result: reproduced, under reading (b) and with the substitute model.** No test has BH p < 0.05 in any of the four panels (smallest BH p 0.21, IT non-reach). Uncorrected, three tests have p < 0.05, all IT: non-reach tau 0.5 at 20 weeks (p = 0.010) and tau 0.9 at 16 weeks (p = 0.028), reach tau 0.5 at 20 weeks (p = 0.044); the CSp panels have none (smallest p 0.16). Median correlations are -0.03 to 0.06 in every panel, group and age. The test is a two-stage substitute for the paper's quantile mixed models, so the outcome rests on that substitution as well as on reading (b).''',
'claim:fig4d-fewer-modulated-pyramidal': '''**Result: reproduced.** With the IDEAS statistic and null, control cells are 59.8, 64.2, 57.1 and 58.9% non-modulated (range 50.4 to 70.4) and MitoPark cells 77.5 and 78.0% at 14 and 16 weeks (> 67.5) and 87.0 and 82.0% at 18 and 20 weeks (> 72); the chi-square test has p < 1e-15 at every age (chi-square 89.3, 70.1, 338.5, 185.8 against the paper's 80.8, 74.7, 494.4, 178.5). The Source Data gives 60.6, 64.3, 55.6, 59.0 and 77.4, 78.6, 88.0, 81.6%. All five seeds give the same outcome (control 56.9 to 64.2%, MitoPark 77.3 to 87.4%). Reading (b) of the claims file with random event times agrees with these categories for 97.3% of cells and gives the same outcome; reading (a), the window mean, does not (14-week chi-square p = 0.51).''',
'claim:fig4e-up-modulation-magnitude': '''**Result: reproduced.** With the IDEAS categories, up-modulated magnitude is greater in MitoPark mice at 18 weeks (BH p = 0.0027) and 20 weeks (BH p = 0.0083); 14 and 16 weeks BH p 0.61 and 0.25. Magnitude reading (b) gives BH p 0.0017 and 0.0054, magnitudes in noise-SD units 0.0031 and 0.0096, and categories by reading (b) 0.0014 and 0.0066. With categories by reading (a) no age is significant.''',
'claim:fig4f-down-modulation-magnitude': '''**Result: partially reproduced.** With the IDEAS categories and magnitude reading (a), the MitoPark down-modulation magnitude is larger at every age, significantly at 16, 18 and 20 weeks (BH p 0.026, 0.0003, 0.033) and not at 14 weeks (0.13): three of four ages. Magnitude reading (b) gives 18 weeks only (BH p 0.0003; 16 and 20 weeks 0.060), which would be not reproduced; magnitudes in noise-SD units give three ages, as reading (a). With categories by reading (a) the MitoPark magnitude is smaller and no age is significant.''',
'claim:fig4g-up-variability': '''**Result: not reproduced.** With the IDEAS categories, pre-grasp variability of up-modulated cells is higher in MitoPark mice at 16 to 20 weeks but not significantly (BH p 0.18 at both 18 and 20 weeks; variability reading (b) 0.26 at both; in noise-SD units 0.20). Only categories by reading (a), which the IDEAS source rules out, give significance at 18 and 20 weeks (BH p 0.011 and 0.034).''',
'claim:fig4h-down-variability': '''**Result: not reproduced.** With the IDEAS categories, BH p is 0.27 at 16 weeks and 0.20 at 18 weeks (MitoPark higher); variability reading (b) and noise-SD units give the same. With categories by reading (a) MitoPark variability is lower, not higher.''',
'claim:fig4l-csp-fewer-modulated': '''**Result: reproduced.** With the IDEAS categories, control CSp cells pooled over ages are 52.2% non-modulated; MitoPark CSp cells are 74.8, 74.6, 84.0 and 83.5% against control 41.2, 57.9, 48.6 and 56.4%, with chi-square p <= 0.00069 at every age; MitoPark 18 and 20 weeks pooled (83.8%) exceed 14 and 16 weeks pooled (74.7%). Reading (b) gives the same; under reading (a) no chi-square test is significant.''',
'claim:supp4-csp-modulation-magnitude-ns': '''**Result: reproduced.** With the IDEAS categories and magnitude reading (a), no contrast in either panel has BH p < 0.05 (in noise-SD units neither). Magnitude reading (b) has one, down-modulated at 18 weeks (BH p = 0.046), which would make the claim not reproduced. The MitoPark down-modulated magnitude is larger at 14, 16 and 18 weeks (estimates -0.12 to -0.52 on the -log scale) and the up-modulated one larger at 14, 18 and 20 weeks.''',
'claim:supp4-csp-variability-not-robust': '''**Result: reproduced, under the claim's reading (b) of 'no robust alterations'.** With the IDEAS categories, one contrast is significant in total, down-modulated at 16 weeks (BH p = 0.045), which meets reading (b) and not reading (a). Variability reading (b) gives none (16 weeks BH p = 0.050); noise-SD units give the same single contrast. With categories by reading (a), up-modulated cells differ at 18 weeks.''',
'claim:supp5e-cluster-modulation-overlap': '''**Result: reproduced.** With the IDEAS categories, all up-modulated cells fall in clusters 2 and 3 and 96% of down-modulated cells in clusters 1, 6 and 7, in both groups; up cells are the most frequent modulated category in clusters 2 and 3 and down cells in 1, 6 and 7; every cluster holds non-modulated cells. Categories by reading (b) give the same; with categories by reading (a), reading (a) of the claim still holds (shares 0.62 to 0.73).''',
'claim:fig7a-reach-decoding-accurate': '''**Result: partially reproduced, under non-reach reading (b).** Group mean balanced accuracy is 0.618, 0.566, 0.604 and 0.639 (control) and 0.577, 0.535, 0.550 and 0.573 (MitoPark) at 14 to 20 weeks: all above 0.5 and below 0.675. Mouse exclusion gives 0.516 to 0.639. Under reading (a), non-reach epochs only, 19 sessions cannot supply as many segments as reaches, and the means include 0.477 (control, 20 weeks) and 0.490 (MitoPark, 18 weeks), which would be not reproduced. The paper's Source Data group means are 0.75 to 0.83.''',
'claim:fig7a-accuracy-no-group-difference': '''**Result: reproduced.** No age contrast has BH p < 0.05 under either non-reach reading and either exclusion (smallest BH p 0.40, reading b with mouse exclusion; reading a with session exclusion 0.71 to 0.76).''',
'claim:fig7b-more-pcs-for-85-percent': '''**Result: reproduced.** MitoPark activity needs a larger share of PCs for 85% of variance: group effect +14.7 percentage points (p = 0.00012) under reading (a) of the denominator, +13.4 under (b), and +11.7 to +14.6 under the other segment and exclusion readings (all p <= 0.0046).''',
'claim:supp6a-weight-variability-no-difference': '''**Result: reproduced.** The SD of cluster weights across folds does not differ between groups at any age (smallest BH p 0.45 with non-reach reading b, 0.11 with reading a).''',
'claim:fig7c-cluster-weights-diverge': '''**Result: not reproduced, under reading (i) and with the substitute model.** With normalised weights (a) no cluster has a group term with p < 0.05 at any age, so the criterion fails; with raw weights (b) clusters 1, 2, 3, 5 and 6 differ at 18 weeks and none at 20 weeks, which fails it too. Reading (ii), the pointwise band, meets the criterion with normalised weights (7 diverging clusters at 18 and 20 weeks against 5 at 14 and 16) and fails with raw weights. Without the AR1 term the bands are too narrow: they mark 2 clusters at 14 weeks, where the paper's group test finds none. Reading (i), the quantity the Source Data reports, is adopted. Non-reach reading (a) gives the same pattern (no cluster under (i) with normalised weights).''',
}
for t,txt in R.items(): set_result(t,txt)
# fig5 result after its code cell (the cell that starts with def fleiss)
i=[j for j,c in enumerate(cells) if src(j).startswith('def fleiss')][0]
if not src(i+1).startswith('**Result'):
    cells.insert(i+1, md('''**Result: blocked (both claims).** The registration itself is not in the data. The variant on the paper's own tracked cells shows what this attempt's categories give: of 146 control CSp cells, 7 (4.8%) are up and 11 (7.5%) down in at least 3 ages, against the paper's 6 (4.1%) and 16 (11.0%); no MitoPark cell is; Fleiss kappa on complete cases is 0.204 (control, 30 cells) and 0.118 (MitoPark, 24 cells), against the paper's 0.273 and 0.114. This attempt's categories agree with the paper's for 86% (control) and 92% (MitoPark) of the tracked entries.'''))
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
print('ok')
PYEOF
python $TMPDIR/ed/edit2.py
```

```
ok
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
p='reproduce_chehade_2026.ipynb'
nb=json.load(open(p)); cells=nb['cells']
src=lambda i: ''.join(cells[i]['source'])
def setsrc(i,s): cells[i]['source']=s.strip('\n').splitlines(keepends=True)
for i,c in enumerate(cells):
    s=src(i)
    if 'The MitoPark down-modulated magnitude is larger at 14, 16 and 18 weeks (estimates -0.12 to -0.52' in s:
        setsrc(i, s.replace('The MitoPark down-modulated magnitude is larger at 14, 16 and 18 weeks (estimates -0.12 to -0.52 on the -log scale)','The MitoPark down-modulated magnitude is larger at every age (estimates -0.04 to -0.52 on the -log scale)'))
# header
s=src(0)
s=s.replace('''| supp3-pairwise-correlation-unchanged | blocked: quantile mixed models (R qgam) not runnable here |''','''| supp3-pairwise-correlation-unchanged | tested, with a two-stage substitute for the quantile mixed models (R qgam) |''')
s=s.replace('''| fig5-stable-csp-fraction, fig5-fleiss-kappa | blocked: no cross-session cell registration in any deposit |''','''| fig5-stable-csp-fraction, fig5-fleiss-kappa | blocked: no cross-session cell registration in the data (a variant on the Source Data's tracked cells is shown) |''')
s=s.replace('''| fig7c-cluster-weights-diverge | blocked: GAMM with AR1 (R mgcv) not runnable here |''','''| fig7c-cluster-weights-diverge | tested, with a mixed model on regression splines without the AR1 term in place of the R mgcv GAMM |''')
old=s[s.index('Method notes that apply throughout'):]
s=s.replace(old,'''Method notes that apply throughout: the paper's mixed models use lmerTest with Kenward-Roger df. Here they are fitted by REML in the helper (`chehade.LMM`, checked against statsmodels MixedLM) with Satterthwaite df, the closest available without R; a variance component estimated at zero is kept as a boundary fit, as lme4 does, and the last cell counts these fits. The IDEAS peri-event workflow is repeated from its public source (github.com/inscopix/ideas-neural-circuit-analysis, commit 7bb9d811), and the noise estimate of the IDEAS deconvolution from CaImAn's GetSn, which that workflow calls (github.com/inscopix/ideas-toolbox-caiman); the deconvolution itself and the event detection, whose source was not found in the public Inscopix repositories, are reimplemented from the Methods (helper `chehade.py`, which says where each parameter comes from). The deposited traces are in units of each cell's noise SD (median noise SD 0.99, data check below), not dF/F. Seeds come from the claims (`zlib.crc32(b"chehade-2026/<claim>")`).''')
setsrc(0,s)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
EOF
grep -c "estimates -0.04 to -0.52" reproduce_chehade_2026.ipynb
```

```
1
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
p='reproduce_chehade_2026.ipynb'
nb=json.load(open(p)); cells=nb['cells']
src=lambda i: ''.join(cells[i]['source'])
def setsrc(i,s): cells[i]['source']=s.strip('\n').splitlines(keepends=True)
def md(s): return {"cell_type":"markdown","metadata":{},"source":s.strip('\n').splitlines(keepends=True)}
i=[j for j,c in enumerate(cells) if src(j).startswith('# Scale of the deposited')][0]
if cells[i+1]['cell_type']!='markdown':
    cells.insert(i+1, md('''The per-cell noise SD of the deposited traces is 0.99 in the median (1st to 99th percentile 0.80 to 1.04) in every cohort, group and recording year: the CNMF-E traces are scaled to unit noise, so trace units are the same across sessions, groups and nVue versions. Their medians vary between sessions (about -0.4 to 1.8), which the baseline subtraction and the post-minus-pre statistics remove.'''))
k=[j for j,c in enumerate(cells) if src(j).startswith('## Summary')][0]
setsrc(k,'''
## Summary

| Claim | Outcome |
|---|---|
| fig1-14wk-similar | blocked (data_missing) |
| fig1-reaching-declines | blocked (data_missing) |
| fig2jk-rusboost-decodes-reaches | reproduced |
| fig2m-reach-epoch-duration | reproduced |
| fig2n-nonreach-event-frequency | not reproduced (assumed) |
| fig2o-reach-event-frequency | not reproduced (assumed) |
| supp2bc-event-auc-unchanged | reproduced (assumed) |
| fig3cg-nonreach-subtypes-unchanged | reproduced (assumed) |
| fig3d-csp-reach-frequency-declines | not reproduced (assumed) |
| fig3h-it-reach-frequency-unchanged | reproduced (assumed) |
| supp2dg-subtype-auc-unchanged | reproduced (assumed) |
| supp3-pairwise-correlation-unchanged | reproduced (assumed) |
| fig4d-fewer-modulated-pyramidal | reproduced |
| fig4e-up-modulation-magnitude | reproduced |
| fig4f-down-modulation-magnitude | partially reproduced |
| fig4g-up-variability | not reproduced |
| fig4h-down-variability | not reproduced |
| fig4l-csp-fewer-modulated | reproduced |
| supp4-csp-modulation-magnitude-ns | reproduced |
| supp4-csp-variability-not-robust | reproduced |
| fig5-stable-csp-fraction | blocked (data_missing) |
| fig5-fleiss-kappa | blocked (data_missing) |
| fig6-seven-functional-clusters | reproduced (seed sensitive) |
| supp5e-cluster-modulation-overlap | reproduced |
| fig6fi-cluster-proportions | partially reproduced |
| fig7a-reach-decoding-accurate | partially reproduced (assumed) |
| fig7a-accuracy-no-group-difference | reproduced |
| fig7b-more-pcs-for-85-percent | reproduced |
| fig7c-cluster-weights-diverge | not reproduced (assumed) |
| supp6a-weight-variability-no-difference | reproduced |
| supp1i-striatal-th-loss | blocked (not_runnable) |
| supp1df-lens-position-matched | blocked (not_runnable) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

How the analysis differs from the paper's: mixed models fitted by REML here with Satterthwaite df in place of lmerTest with Kenward-Roger df; the IDEAS deconvolution and event detection reimplemented from the Methods without the denoising step; the peri-event classification follows the public IDEAS source; the quantile mixed models of Supp. Fig. 3 and the GAMM of Fig. 7C replaced by stated substitutes (session quantiles in a linear mixed model; regression splines in a linear mixed model without the AR1 term); which SD the event threshold uses and which periods supply non-reach segments are not stated, and each was run under every reading (the adopted ones are the SD of the baseline-subtracted trace where the readings disagree, and non-reach segments from any period outside the 2-s windows of reaches); the IT cohort's reach times are the subset in the newest deposit version, not all reaches; RUSBoost and the logistic regression were run under the claim's seed only.

What was found about the data: DANDI:002042 holds only raw videos, so none of the claims can be tested from it alone; four DANDI session labels name another mouse or age; in Zenodo record 20213678, 50 of 96 reach files (49 of the IT cohort's sessions) are one identical 10-reach placeholder; the newest version's reach files hold only reaches more than about 1 s after the previous one, not all reaches and not the 2-s isolation the Methods describe; no deposit holds every reach with its outcome or the cross-session cell registration (the Source Data lists the tracked cells by name).
''')
# remove stale result for peri text "Reading (a), the mean over the window, is the main one" done in edit1
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
EOF
grep -n "Wald\|LMM_FALLBACKS\|main one; (b)" reproduce_chehade_2026.ipynb chehade.py README.md | head
```

```
README.md:46:"assumed" rest on the reading adopted. The mixed models are statsmodels MixedLM with Wald z tests,
```

**Agent calls Bash**

```bash
python - <<'EOF'
src=open('chehade.py').read()
a='''Both are run;
    where they disagree the literal reading is adopted (assumption).'''
assert a in src
src=src.replace(a,'''Both are run;
    where they disagree the trace SD is adopted (assumption): the Methods apply the detection
    to the denoised traces, from which the deconvolution has removed the noise, so the SD
    available on the trace the rule is applied to is the SD of that trace.''')
open('chehade.py','w').write(src)
import json, ast
nb=json.load(open('reproduce_chehade_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code':
        try: ast.parse(''.join(c['source']))
        except SyntaxError as e: print(i,e)
print("parsed")
EOF
sed -n 1,61p README.md
```

```
parsed
# Chehade et al. (2026) from DANDI:002042 and the paper's Zenodo deposit

Tests the findings of [Chehade et al. (2026)](https://doi.org/10.64898/2026.05.29.728524) on M1
calcium imaging in MitoPark mice and littermate controls.
[DANDI:002042](https://dandiarchive.org/dandiset/002042/0.261028.2212) holds the raw one-photon
videos of 103 sessions of 28 mice and nothing derived from them, so the analysis runs on the CNMF-E
traces, cell lists and reach times of the paper's Zenodo deposit (records
[20213678](https://doi.org/10.5281/zenodo.20213678) and
[24798336](https://doi.org/10.5281/zenodo.24798336)). Each of the 103 trace files is linked to a
DANDI file by subject and age, and its row count equals the video's frame count.

| Claim | Outcome |
|---|---|
| Reaching at 14 weeks, and its decline from 16 weeks (Fig. 1B-C, two claims) | Blocked: data missing |
| RUSBoost decodes reaches above shuffled data (Fig. 2J-K) | Reproduced |
| Reach epochs shorten in MitoPark mice (Fig. 2M) | Reproduced |
| Event frequency lower in non-reach and reach epochs, by stated percentages (Fig. 2N, 2O) | Not reproduced (assumed) |
| Event AUC unchanged (Supp. Fig. 2B-C) | Reproduced (assumed) |
| CSp and IT frequency unchanged in non-reach epochs; IT unchanged in reach epochs (Fig. 3C, G, H) | Reproduced (assumed) |
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
s=open('README.md').read()
reps=[
('| Pairwise correlations unchanged (Supp. Fig. 3) | Blocked: not runnable |','| Pairwise correlations unchanged (Supp. Fig. 3) | Reproduced (assumed) |'),
('| Fewer modulated neurons in MitoPark mice (Fig. 4D) | Reproduced (assumed) |','| Fewer modulated neurons in MitoPark mice (Fig. 4D) | Reproduced |'),
('| Larger up-modulation magnitude at 18 and 20 weeks (Fig. 4E) | Reproduced (assumed) |','| Larger up-modulation magnitude at 18 and 20 weeks (Fig. 4E) | Reproduced |'),
('| Larger down-modulation magnitude at all ages (Fig. 4F) | Partially reproduced (assumed) |','| Larger down-modulation magnitude at all ages (Fig. 4F) | Partially reproduced |'),
('| Larger variability, up- and down-modulated (Fig. 4G, 4H) | Not reproduced (assumed) |','| Larger variability, up- and down-modulated (Fig. 4G, 4H) | Not reproduced |'),
('| Fewer modulated CSp neurons (Fig. 4L) | Reproduced (assumed) |','| Fewer modulated CSp neurons (Fig. 4L) | Reproduced |'),
('| CSp magnitude and variability not robustly changed (Supp. Fig. 4, two claims) | Reproduced (assumed) |','| CSp magnitude and variability not robustly changed (Supp. Fig. 4, two claims) | Reproduced |'),
('| Clusters overlap modulation categories (Supp. Fig. 5E) | Reproduced (assumed) |','| Clusters overlap modulation categories (Supp. Fig. 5E) | Reproduced |'),
('| Balanced accuracy does not differ between groups (Fig. 7A) | Reproduced (assumed) |','| Balanced accuracy does not differ between groups (Fig. 7A) | Reproduced |'),
('| Cluster weights diverge (Fig. 7C) | Blocked: not runnable |','| Cluster weights diverge (Fig. 7C) | Not reproduced (assumed) |'),
('''The paper leaves several method details open: which SD the event threshold uses, which statistic
the IDEAS peri-event workflow tests against its shuffles, and which periods supply the non-reach
segments of the logistic regression. Each was run under every reading, and outcomes marked
"assumed" rest on the reading adopted. The mixed models are statsmodels MixedLM with Wald z tests,
not lmerTest with Kenward-Roger df.''','''The paper leaves some method details open: which SD the event threshold uses and which periods
supply the non-reach segments of the logistic regression. Each was run under every reading, and
outcomes marked "assumed" rest on the reading adopted. The statistic of the IDEAS peri-event
workflow is taken from its public source. The mixed models are fitted by REML with Satterthwaite
df, the closest to the paper's Kenward-Roger df that can be computed without R. The quantile
mixed models of Supp. Fig. 3 and the GAMM of Fig. 7C are replaced by stated substitutes.'''),
('''sources, against 7.5% and 7.2% with the reaches moved 30 s; true above shifted in 93 of 94 sessions).''','''sources, against 7.5% and 7.2% with the reaches moved 30 s; true above shifted in 93 of 94 sessions);
the deposited traces are scaled to unit noise SD (median 0.99 in every cohort, group and
recording year), so their units are the same across sessions; the REML fits match statsmodels
MixedLM on simulated data.'''),
]
for a,b in reps:
    assert a in s, a
    s=s.replace(a,b)
open('README.md','w').write(s)
EOF
cd  && python - <<'EOF'
import re
p='entries/chehade-2026/entry.yaml'
s=open(p).read()
s=s.replace('''reach decoding, peri-event modulation, functional clusters and logistic-regression decoding; the
  behaviour scores, cross-session cell tracking, histology and the R-only models are blocked.''','''reach decoding, peri-event modulation, functional clusters, pairwise correlations and
  logistic-regression decoding; the behaviour scores, cross-session cell tracking and histology are
  blocked.''')
open(p,'w').write(s)
EOF
grep -n "blocked" entries/chehade-2026/entry.yaml; date -u
```

```
11:  blocked.
Sun Dec 13 01:55:25 UTC 2026
```

**Agent calls Bash**

```bash
grep -i "^patsy" entries/chehade-2026/requirements.lock.txt; time python tools/entry.py run entries/chehade-2026 2>&1 | tail -15
```

```
patsy==1.0.3 \
Installed kernelspec registry-chehade-2026 in executed/chehade-2026/.venv/share/jupyter/kernels/registry-chehade-2026
pass  reproduce_chehade_2026.ipynb  (1698 s)

real	28m21.472s
user	36m9.005s
sys	0m52.336s
```

**Agent calls Bash**

```bash
date -u; python - <<'EOF'
import json
nb=json.load(open('executed/chehade-2026/reproduce_chehade_2026.ipynb'))
def out(c): return ''.join(''.join(o.get('text','')) if 'text' in o else ''.join(o.get('data',{}).get('text/plain','')) for o in c.get('outputs',[]))
for c in nb['cells']:
    if c['cell_type']!='code': continue
    o=out(c); tags=c['metadata'].get('tags') or []
    for o2 in c.get('outputs',[]):
        if o2.get('output_type')=='error': print("ERROR", tags, o2.get('ename'))
    for key in ['group effect holds','reduction (%), per-cell means','significant:','cat_i |','clusters with p','criterion met','tests significant under','notebook run time','means by group and age (events/min, trace','this attempt:','silhouette:']:
        for line in o.splitlines():
            if key in line: print(tags[:1], line[:230])
EOF
```

```
Sun Dec 13 02:24:00 UTC 2026
['claim:fig2n-nonreach-event-frequency']   cells 11358 (outliers dropped 260); interaction F = 1.79, ddf 57.9, p = 0.1593; group effect (additive model) -0.416 events/min, df 22.6, p = 0.08038; group effect holds by the criterion: False
['claim:fig2n-nonreach-event-frequency']   cells 11215 (outliers dropped 403); interaction F = 1.73, ddf 58.7, p = 0.1711; group effect (additive model) -0.399 events/min, df 23.4, p = 0.07977; group effect holds by the criterion: False
['claim:fig2n-nonreach-event-frequency']   cells 11435 (outliers dropped 183); interaction F = 1.65, ddf 57.3, p = 0.1882; group effect (additive model) -0.448 events/min, df 22.1, p = 0.07897; group effect holds by the criterion: False
['claim:fig2n-nonreach-event-frequency']   cells 11420 (outliers dropped 198); interaction F = 1.98, ddf 51.4, p = 0.1284; group effect (additive model) -0.150 events/min, df 22.9, p = 0.002449; group effect holds by the criterion: True
['claim:fig2n-nonreach-event-frequency']   cells 11237 (outliers dropped 381); interaction F = 1.52, ddf 56.4, p = 0.2204; group effect (additive model) -0.154 events/min, df 23.5, p = 0.001432; group effect holds by the criterion: True
['claim:fig2n-nonreach-event-frequency']   cells 11504 (outliers dropped 114); interaction F = 1.87, ddf 54.2, p = 0.1456; group effect (additive model) -0.168 events/min, df 26.2, p = 0.0006004; group effect holds by the criterion: True
['claim:fig2n-nonreach-event-frequency']   cells 6241 (outliers dropped 157); interaction F = 3.68, ddf 23.9, p = 0.02601; group effect (additive model) -0.739 events/min, df 10.8, p = 0.1389; group effect holds by the criterion: False
['claim:fig2n-nonreach-event-frequency']   reduction (%), per-cell means: {14: 11.8, 16: 6.1, 18: 11.7, 20: 18.7} | within tolerance: 2 of 4
['claim:fig2n-nonreach-event-frequency']   reduction (%), per-cell means: {14: 11.4, 16: 5.6, 18: 12.0, 20: 18.0} | within tolerance: 2 of 4
['claim:fig2n-nonreach-event-f
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
nb=json.load(open('executed/chehade-2026/reproduce_chehade_2026.ipynb'))
for c in nb['cells']:
    if 'claim:fig2n-nonreach-event-frequency' in (c['metadata'].get('tags') or []):
        o=''.join(''.join(x.get('text','')) for x in c['outputs'])
        print(o[o.index('means by group and age (events/min, trace'):])
EOF
```

```
means by group and age (events/min, trace SD, after outliers):
group    ctl     mp
age                
14     1.523  1.380
16     1.502  1.359
18     1.467  1.373
20     1.546  1.300
```

**Agent calls Bash**

```bash
cp entries/chehade-2026/requirements.lock.txt $TMPDIR/lock.bak && sed -i 's/^openpyxl$/openpyxl\npatsy/' entries/chehade-2026/requirements.in && cat entries/chehade-2026/requirements.in && python tools/entry.py lock entries/chehade-2026 2>&1 | tail -3 && diff $TMPDIR/lock.bak entries/chehade-2026/requirements.lock.txt | head -20
```

```
fsspec
aiohttp
requests
remfile
h5py
numpy
pandas
scipy
statsmodels
scikit-learn
openpyxl
patsy
wrote chehade-2026/requirements.lock.txt (Python 3.13, with hashes)
886c886,888
<     # via statsmodels
---
>     # via
>     #   -r requirements.in
>     #   statsmodels
```

**Agent calls Bash**

```bash
date -u; sed -n 1,80p transcripts/chehade-2026/verifier-1-report.md | head -5 >/dev/null; ls transcripts/chehade-2026/; grep -n "date:\|verifier" attempts/allen-2026-01.yaml | head
```

```
Sun Dec 13 02:24:12 UTC 2026
author-report.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
verifier-1.md
11:date: '2026-11-25'
607:- date: '2026-11-25'
611:    and the claims file, with the paper's full text. The verifier checked the Dryad file list for the blocked
613:    attempt record and took the claims from the claims file. Its report is transcripts/allen-2026/verifier-1-report.md.
864:- date: '2026-11-25'
868:    record, with the paper's full text (round 2). Its report is transcripts/allen-2026/verifier-2-report.md.
```

**Agent calls Bash**

```bash
sed -n 600,625p attempts/allen-2026-01.yaml; head -c 600 transcripts/chehade-2026/verifier-1.md
```

```
PCA of the 12 samples alone, which the chunk's last line also calls.
- kind: paper_inconsistency
  statement: Supplementary Table 2 prints Welch's ANOVA for hemolymph pH as W = 5.983 on 2 and 9.196 df with
    p = 0.00965; that W on those df gives p = 0.022. The p-values of Dunnett's T3 for pH (0.391 and 0.754 for
    the pairs with acute-OA) and its intervals also do not follow from the deposited values with the studentized
    maximum modulus; the intervals imply a critical value near 1.96.
verifications:
- date: '2026-11-25'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper module
    and the claims file, with the paper's full text. The verifier checked the Dryad file list for the blocked
    claims and tested the statistics helpers (dunnett_t3, welch_anova) against independent checks. It had no
    attempt record and took the claims from the claims file. Its report is transcripts/allen-2026/verifier-1-report.md.
  results:
  - claim: fig1b-metabolic-rate
    agrees: true
    outcome: reproduced
    reason: Means 16.88, 18.93 and 23.88, and +41.5%, are all within tolerance. ANOVA p = 0.0375; Tukey control
      vs chronic p = 0.030, the acute-OA pairs 0.64 and 0.17. The deposit has 26 squid, while the paper's ANOVA
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ed/rec.py <<'PYEOF'
import yaml
p='attempts/chehade-2026-01.yaml'
r=yaml.safe_load(open(p))
O={o['claim']:o for o in r['outcomes']}
WALD='Mixed models are statsmodels MixedLM with Wald z tests, not lmerTest with Kenward-Roger df.'
SATT='Mixed models fitted by REML in the helper (chehade.LMM, which matches statsmodels MixedLM) with Satterthwaite df, not lmerTest with Kenward-Roger df, which needs R pbkrtest.'
def fixdev(o):
    d=o.get('deviations',[])
    out=[]
    for x in d:
        x=x.replace('Mixed models are statsmodels MixedLM with Wald z tests, not lmerTest with Kenward-Roger df.', SATT)
        x=x.replace('Mixed models with Wald z tests (as fig2jk).','Mixed models with Satterthwaite df (as fig2jk).')
        x=x.replace('; Wald z tests.','; Satterthwaite df in place of Kenward-Roger df.')
        x=x.replace(', and Wald z tests (as fig2n).',', and Satterthwaite df (as fig2n).')
        x=x.replace('Rests on the non-reach reading adopted in fig7a-reach-decoding-accurate; Wald z tests.','Satterthwaite df in place of Kenward-Roger df.')
        out.append(x)
    if d: o['deviations']=out
for o in r['outcomes']: fixdev(o)
def setn(c, notes, **kw):
    o=O[c]; o['notes']=notes
    for k,v in kw.items():
        if v is None: o.pop(k,None)
        else: o[k]=v
NB='reproduce_chehade_2026.ipynb'
setn('fig1-14wk-similar', 'The success rate needs every reach of every session with its outcome. DANDI holds only videos. Zenodo record 20213678 holds all reach times of the CSp cohort without outcomes and a 10-reach placeholder for 49 IT sessions; records 23734033 and 24798336 hold outcomes only for the reaches more than about 1 s after the previous one. The behaviour videos (39 GB, record 24798336) would need the BORIS scoring repeated. The reach-count half was modelled on the CSp cohort only (n_reach ~ group * age + (1 | mouse)), which decides nothing about the claim; at 14 weeks control 271.8 and MitoPark 170.4 reaches, BH p = 0.32.')
setn('fig1-reaching-declines', 'As fig1-14wk-similar. In the CSp cohort (all reaches, record 20213678) mean reaches are 271.8, 152.2, 160.2 and 186.2 (control) and 170.4, 142.3, 35.8 and 50.0 (MitoPark) at 14 to 20 weeks, with 7, 7, 6 and 3 MitoPark mice; the MitoPark to control ratio falls from 0.63 to 0.22 and 0.27, and the contrasts at 18 and 20 weeks have BH p = 0.18. The success share among the newest version''s labelled reaches is 8.2 to 9.5% (control) and 0.9 to 7.0% (MitoPark). Neither is the paper''s measure in both cohorts.'.replace("''","'"))
setn('fig2jk-rusboost-decodes-reaches', '94 of 103 sessions had enough reach frames for a fit. Real F1 exceeds the per-cell shuffled F1 at all 8 group and age contrasts (BH p < 0.0001 each); mean real F1 0.35 to 0.41 (control) and 0.20 to 0.31 (MitoPark), shuffled 0.02 to 0.09; real above shuffled in all 94 sessions. The code''s row shuffle and the CSp cohort alone give 8 of 8 as well. MitoPark F1 is below the paper''s 0.38 to 0.45. The random frame-level holdout of rusboost.m lets autocorrelated neighbouring frames fall on both sides of the split, which the criterion keeps.'.replace("''","'"))
setn('fig2m-reach-epoch-duration', 'Under reading (a), mean reach-epoch duration, MitoPark durations are shorter at 16, 18 and 20 weeks (BH p 0.00024, < 0.00001, < 0.00001; 14 weeks p = 0.11) and the MitoPark to control ratio falls from 0.51 at 14 weeks to 0.13 at 20 weeks. Reading (b), total duration, gives BH p 0.0018 or less at 16 to 20 weeks and a ratio from 0.67 to 0.28. The CSp cohort alone, with all reaches, gives the same pattern (BH p 0.042, 0.0005, 0.015).')
o=O['fig2n-nonreach-event-frequency']
o['measured']=[11.8,6.1,11.7,18.7]
o['notes']=('Noise SD (CaImAn GetSn on the raw trace, given as measured): interaction p = 0.16, group effect of the additive model -0.42 events/min, p = 0.080, so the group effect does not hold; reductions 11.8, 6.1, 11.7 and 18.7% from per-cell means (two within tolerance) and 7.9, 7.6, 15.0 and 20.7% from the model means (one). SD of the baseline-subtracted trace: group effect p = 0.0024; reductions 9.4, 9.5, 6.4 and 15.9% (per-cell) and 8.8, 8.6, 6.7 and 16.4% (model), none within tolerance. Neither reading meets the partial rule at 3 MADs. Two variants would: the trace SD at 2.5 MADs (11.3 and 10.4% within tolerance), and the additive model''s means under the trace SD (9.7 to 10.2% at every age, two within tolerance), which by construction differ little between ages. Control frequency at 14 weeks is 3.51 (noise SD) and 1.52 events/min (trace SD) against the paper''s 2.22, so the detector differs from the paper''s.').replace("''","'")
o['deviations']=['The IDEAS deconvolution (denoising) is not repeated; events are detected on the raw CNMF-E trace smoothed over 5 frames, with the baseline and event rules of the Methods. The noise SD is CaImAn''s GetSn (Welch PSD, median method, 0.25 to 0.5), which the IDEAS Deconvolution workflow calls (github.com/inscopix/ideas-toolbox-caiman).'.replace("''","'"),
 'Which SD the 2-SD threshold uses is not stated; both readings were run and give the same outcome. Assumption on the denoising and detection implementation.',
 'MAD outlier cut-off not stated; 3 scaled MADs within each group and age (claims), with 2.5 and 3.5 as variants.',
 'The interaction is tested by an F test with Satterthwaite denominator df, not KRmodcomp. '+SATT]
o=O['fig2o-reach-event-frequency']
o['measured']=[10.9,2.5,18.5,20.4]
o['notes']='Noise SD: interaction p = 0.18, additive group effect p = 0.13, so the group effect does not hold; reductions 10.9, 2.5, 18.5 and 20.4% (per-cell) and 7.2, 0.0, 18.9 and 21.6% (model), one within tolerance in each. Trace SD: the interaction is significant (p = 0.00015), so the group effect is read from the age contrasts, significant at 18 and 20 weeks (BH p < 0.0001) and not at 14 and 16 weeks (BH p 0.10 and 0.20); reductions 15.8, 9.6, 54.7 and 33.9% (per-cell) and 13.7, 10.0, 53.8 and 36.8% (model), one within tolerance. No reading or cut-off meets the partial rule. Reach minus non-reach reductions are -0.9, -3.6, 6.8 and 1.7 points (noise SD) and 6.4, 0.1, 48.3 and 18.0 points (trace SD).'
o=O['supp2bc-event-auc-unchanged']
o['notes']='With the SD of the baseline-subtracted trace no age contrast of log AUC has BH p < 0.05 in either epoch type (smallest 0.13). With the noise SD one contrast per epoch type is significant, non-reach 20 weeks (BH p = 0.038, MitoPark higher) and reach 18 weeks (BH p = 0.0004, MitoPark lower), which would make the claim not reproduced.'
o['deviations']=['The two readings of the event threshold''s SD give different outcomes. The SD of the baseline-subtracted trace is adopted. The Methods apply the detection to the denoised traces ("the Ca2+ event detection algorithm was applied to the denoised traces", Methods, Ca2+ events detection), from which the deconvolution has removed the noise, so the SD available on the trace the rule is applied to is the SD of that trace; the noise estimate the Methods describe belongs to the deconvolution step.'.replace("''","'"),
 'Event detection without the IDEAS denoising, and Satterthwaite df (as fig2n).']
setn('fig3cg-nonreach-subtypes-unchanged','No CSp or IT contrast in non-reach epochs has BH p < 0.05 under either SD reading and any MAD cut-off (smallest BH p 0.15 noise SD, 0.18 trace SD, at 3 MADs). The CSp reductions are 12 to 21% (noise SD, per-cell means), so the means do differ, without significance. 2031 tdTomato-labelled accepted cells, CSp in the CSp cohort and IT in the IT cohort.')
o=O['fig3d-csp-reach-frequency-declines']
o['measured']=[6.9,26.9,55.3]
o['notes']='Noise SD (given as measured), CSp reductions at 16, 18 and 20 weeks are 6.9, 26.9 and 55.3% from per-cell means and 3.8, 28.3 and 59.3% from model means (BH p 0.92, 0.19, 0.0047; 14 weeks 24.9%, BH p 0.31). Trace SD, 12.4, 32.8 and -6.2% (BH p 0.40, 0.006, 0.61; 14 weeks 35.3%, BH p 0.026). No reduction is within tolerance of 22, 45 and 88% under either reading of the SD or of the percentage, and the 18- and 20-week contrasts are not both significant.'
setn('fig3h-it-reach-frequency-unchanged','No IT contrast in reach epochs has BH p < 0.05 under either SD reading and any cut-off; the smallest is 0.157 (noise SD, 2.5 MADs, 18 weeks).')
setn('supp2dg-subtype-auc-unchanged','With the noise SD one contrast of the 16 is significant, CSp reach epochs at 18 weeks (BH p = 0.022, MitoPark lower); with the trace SD none. No cell type and epoch type has significant contrasts at two or more ages under either reading.')
o=O['supp3-pairwise-correlation-unchanged']
o.clear(); o.update(claim='supp3-pairwise-correlation-unchanged', outcome='reproduced', assumed=True, notebook=NB, output='claim:supp3-pairwise-correlation-unchanged',
 notes='Under reading (b) no test has BH p < 0.05 in any of the four panels (smallest BH p 0.21, IT non-reach). Uncorrected, three tests have p < 0.05, all IT (non-reach tau 0.5 at 20 weeks, p = 0.010, and tau 0.9 at 16 weeks, p = 0.028; reach tau 0.5 at 20 weeks, p = 0.044); the CSp panels have none (smallest p 0.16). Median correlations are -0.03 to 0.06 in every panel, group and age. 47 CSp and 48 IT sessions had at least 3 pairs.',
 deviations=['The quantile additive mixed models (R qgam) are replaced by a two-stage substitute. The tau-quantile (0.1, 0.25, 0.5, 0.75, 0.9) of each session''s pairwise correlations, then q ~ group * age + log(length) + (1 | mouse), age contrasts with Satterthwaite df. The period length enters linearly on the log scale, not as a smooth, and the random effects for each cell of a pair are not modelled. R is not available in the runner.'.replace("''","'"),
  'Reading (b) of the correction (BH across the 20 tests of a panel) is the one the claims file judges; the outcome rests on it and on the substitute model.',
  'Correlations of the raw CNMF-E traces of tdTomato-labelled cells in the longest reach epoch and the longest non-reach epoch of each session (01_Compute_Correlations.R); IT reach epochs come from the subset of reaches in record 24798336.'])
O['supp3-pairwise-correlation-unchanged']=o
PEDEV=['The classification follows the IDEAS peri-event workflow''s public source (github.com/inscopix/ideas-neural-circuit-analysis, analysis/peri_event_workflow.py, commit 7bb9d811), which the claims file says settles the open statistic. The statistic is the mean post-minus-pre difference (pre -1 to 0 s, post 0 to +1 s, each including the event frame), and the null comes from 1000 circular shifts of the event train. Readings (a) and (b) of the claims file, with random event times, are shown as variants. The paper ran the workflow on IDEAS; that its version matches the public source is assumed.'.replace("''","'"),
 'Classified on the raw CNMF-E trace smoothed over 5 frames, not on the IDEAS denoised trace. The deposited traces are in units of noise SD (median 0.99 in every cohort, group and year), not dF/F.',
 'Isolated reaches of the IT cohort are taken from the subset of reaches in record 24798336, so a reach preceded within 2 s by a dropped reach can count as isolated.']
o=O['fig4d-fewer-modulated-pyramidal']
o.pop('assumed',None); o['measured']=[57.1,64.2]
o['notes']='With the IDEAS statistic and null, control cells are 59.8, 64.2, 57.1 and 58.9% non-modulated and MitoPark cells 77.5, 78.0, 87.0 and 82.0% at 14 to 20 weeks; the chi-square test of each 2 x 3 table has p < 1e-15 (chi-square 89.3, 70.1, 338.5, 185.8 against the paper''s 80.8, 74.7, 494.4, 178.5). The Source Data gives 60.6, 64.3, 55.6, 59.0 and 77.4, 78.6, 88.0, 81.6%. All five seeds give the same outcome (control 56.9 to 64.2%, MitoPark 77.3 to 87.4%). Reading (b) of the claims file agrees with these categories for 97.3% of cells and gives the same outcome; under reading (a) the 14-week chi-square has p = 0.51. 11,246 of 11,618 cells classified; 2 sessions had fewer than 2 isolated reaches. Measured are the lowest and highest control proportions.'.replace("''","'")
o['deviations']=PEDEV
DEP='The categories are those of fig4d (IDEAS statistic and null).'
o=O['fig4e-up-modulation-magnitude']; o.pop('assumed',None)
o['notes']='Up-modulated magnitude is greater in MitoPark mice at 18 weeks (BH p = 0.0027) and 20 weeks (BH p = 0.0083); 14 and 16 weeks BH p 0.61 and 0.25. Magnitude reading (b) gives BH p 0.0017 and 0.0054, magnitudes divided by each cell''s noise SD 0.0031 and 0.0096, and categories by reading (b) 0.0014 and 0.0066. With categories by reading (a) no age is significant.'.replace("''","'")
o['deviations']=[DEP,'Magnitudes are in the units of the deposited traces (noise SD), not dF/F; dividing by each cell''s noise SD is shown as a variant.'.replace("''","'"), 'Satterthwaite df in place of Kenward-Roger df.']
o=O['fig4f-down-modulation-magnitude']; o.pop('assumed',None)
o['notes']='The MitoPark down-modulation magnitude is larger at every age, significantly at 16, 18 and 20 weeks (BH p 0.026, 0.0003, 0.033) and not at 14 weeks (0.13): three of four ages. Magnitude reading (b) gives 18 weeks only (BH p 0.0003; 16 and 20 weeks 0.060), which would be not reproduced; magnitudes in noise-SD units give three ages. With categories by reading (a) the MitoPark magnitude is smaller and no age is significant.'
o['deviations']=[DEP,'Magnitudes in trace units (noise SD); Satterthwaite df.']
o=O['fig4g-up-variability']; o.pop('assumed',None)
o['notes']='Variability of up-modulated cells before grasp onset is higher in MitoPark mice at 16 to 20 weeks, not significantly (BH p 0.18 at both 18 and 20 weeks; variability reading (b) 0.26 at both; noise-SD units 0.20). Only categories by reading (a), which the IDEAS source rules out, give significance at 18 and 20 weeks (BH p 0.011 and 0.034).'
o['deviations']=[DEP,'Satterthwaite df in place of Kenward-Roger df.']
o=O['fig4h-down-variability']; o.pop('assumed',None)
o['notes']='BH p 0.27 at 16 weeks and 0.20 at 18 weeks (MitoPark higher); variability reading (b) and noise-SD units give the same. With categories by reading (a) MitoPark variability is lower than control, significantly at 18 and 20 weeks.'
o['deviations']=[DEP,'Satterthwaite df in place of Kenward-Roger df.']
o=O['fig4l-csp-fewer-modulated']; o.pop('assumed',None); o['measured']=52.2
o['notes']='Control CSp cells pooled over ages are 52.2% non-modulated; MitoPark CSp cells are 74.8, 74.6, 84.0 and 83.5% against control 41.2, 57.9, 48.6 and 56.4% (Source Data 40, 59.5, 46.9, 54.2), chi-square p <= 0.00069 at each age; MitoPark 18 and 20 weeks pooled (83.8%) exceed 14 and 16 weeks (74.7%). Reading (b) gives the same; under reading (a) no chi-square test is significant. 1,272 CSp cells from 14 mice.'
o['deviations']=[DEP]
o=O['supp4-csp-modulation-magnitude-ns']; o.pop('assumed',None)
o['notes']='With magnitude reading (a) no contrast of up- or down-modulated CSp magnitude has BH p < 0.05 (in noise-SD units neither). Magnitude reading (b) has one, down-modulated at 18 weeks (BH p = 0.046), which would make the claim not reproduced. The MitoPark down-modulated magnitude is larger at every age (estimates -0.04 to -0.52 on the -log scale) and the up-modulated one larger at 14, 18 and 20 weeks, the trend the paper describes. Group sizes are small (4 to 82 cells).'
o['deviations']=[DEP,'Satterthwaite df in place of Kenward-Roger df.']
o=O['supp4-csp-variability-not-robust']; o.pop('assumed',None)
o['notes']='One significant contrast in total, down-modulated at 16 weeks (BH p = 0.045), which meets reading (b) of the claim and not reading (a). Variability reading (b) gives none (16 weeks BH p = 0.050); noise-SD units give the same single contrast. With categories by reading (a), up-modulated cells differ at 18 weeks.'
o['deviations']=[DEP,'Satterthwaite df in place of Kenward-Roger df.']
O['fig5-stable-csp-fraction']['notes']='The test needs each cell matched across sessions (CaImAn register_multisession on IDEAS). The deposit''s data files name cells per session only and hold no footprints or cross-session map; DANDI holds only the videos. Repeating CNMF-E and the registration from the 593 GB of DANDI videos was not attempted. The Source Data sheets Fig5.C and Fig5.D list the paper''s tracked CSp cells by name per session, which is the paper''s result. As a variant that does not decide the outcome, this attempt''s IDEAS categories on those cells give 7 (4.8%) up and 11 (7.5%) down in at least 3 ages among 146 control cells, against the paper''s 6 (4.1%) and 16 (11.0%), and none in MitoPark mice; they agree with the paper''s categories for 86% (control) and 92% (MitoPark) of the entries.'.replace("''","'")
O['fig5-stable-csp-fraction']['notebook']=NB
O['fig5-fleiss-kappa']['notes']='Depends on fig5-stable-csp-fraction, blocked for the missing cross-session registration. On the paper''s tracked cells (variant, as fig5-stable-csp-fraction) this attempt''s categories give a Fleiss kappa on complete cases of 0.204 (control, 30 cells) and 0.118 (MitoPark, 24 cells), against the paper''s 0.273 and 0.114.'.replace("''","'")
O['fig5-fleiss-kappa']['notebook']=NB
o=O['supp5e-cluster-modulation-overlap']; o.pop('assumed',None)
o['notes']='All up-modulated cells fall in clusters 2 and 3 and 96% of down-modulated cells in clusters 1, 6 and 7, in both groups; up cells are the most frequent modulated category in 2 and 3 and down cells in 1, 6 and 7; every cluster has non-modulated cells. Categories by reading (b) give the same. With categories by reading (a), reading (a) of the claim still holds (0.62 to 0.73) and reading (b) fails in controls (cluster 3 has 130 down and 125 up cells).'
o['deviations']=[DEP+' Clusters numbered by matching their profiles to the paper''s (fig6).'.replace("''","'")]
o=O['fig7a-reach-decoding-accurate']
o['notes']='Non-reach reading (b), session exclusion. Group mean balanced accuracy is 0.618, 0.566, 0.604, 0.639 (control) and 0.577, 0.535, 0.550, 0.573 (MitoPark), all above 0.5 and below 0.675; mouse exclusion gives 0.516 to 0.639. Under reading (a), non-reach epochs only, 19 sessions cannot supply as many segments as reaches and the means include 0.477 (control, 20 weeks) and 0.490 (MitoPark, 18 weeks), which would be not reproduced. Under reading (b) one session is dropped (14w_ncb2647, 163 reaches and 184 windows). The Source Data''s group means are 0.75 to 0.83. 6 sessions had fewer than 5 isolated reaches, and 7 have no reach file.'.replace("''","'")
o['deviations']=['Which periods supply the non-reach segments is not stated and the readings give different outcomes. Reading (b), any 2-s window that does not overlap the 2-s window of any reach, is adopted, since under reading (a) many sessions the paper analysed could not supply enough segments.',
 'Run under the claim''s seed only (time limit).'.replace("''","'"),
 'Segments from the 5-frame smoothed raw traces, z-scored, not the denoised traces; Firth logistic regression implemented in Python. For the IT cohort the windows of the reaches missing from record 24798336 cannot be excluded.']
o=O['fig7a-accuracy-no-group-difference']; o.pop('assumed',None)
o['notes']='No age contrast has BH p < 0.05 under either non-reach reading and either exclusion (smallest BH p 0.40, reading b with mouse exclusion; reading a with session exclusion 0.71 to 0.76).'
o['deviations']=['Satterthwaite df in place of Kenward-Roger df.']
o=O['fig7b-more-pcs-for-85-percent']
o['notes']='The MitoPark group needs a larger share of PCs, +14.7 percentage points (p = 0.00012) with denominator (a) and +13.4 with (b) under non-reach reading (b); +11.7 to +14.6 under the other segment and exclusion readings, all p <= 0.0046. Means are 40 to 53% (control) and 45 to 65% (MitoPark). The group effect is tested in the additive model with Satterthwaite df, not anova with Kenward-Roger df.'
o['deviations']=['Run under the claim''s seed only (time limit); Satterthwaite df.'.replace("''","'")]
o=O['fig7c-cluster-weights-diverge']
o.clear(); o.update(claim='fig7c-cluster-weights-diverge', outcome='not_reproduced', assumed=True, notebook=NB, output='claim:fig7c-cluster-weights-diverge',
 notes='Under reading (i), the group term, no cluster diverges at any age with normalised weights (a), and with raw weights (b) clusters 1, 2, 3, 5 and 6 diverge at 18 weeks and none at 20 weeks; the criterion fails under both. Under reading (ii), the pointwise band, normalised weights meet it (clusters 1, 2, 5 and 7 at 18 weeks and 2, 5 and 6 at 20 weeks, 7 against 5 at 14 and 16 weeks) and raw weights do not. Without the AR1 term the bands are too narrow: they mark clusters 3 and 7 at 14 weeks, where the paper''s group test finds none. Non-reach reading (a) gives no cluster under (i) with normalised weights.'.replace("''","'"),
 deviations=['The mgcv GAMM with AR1 residuals (Figure7_CoefficientCurvesAnalysis.R) is replaced by a linear mixed model w ~ group + cr(time, 6 df) + group x cr(time, 6 df) + (1 | mouse), unpenalised cubic regression splines centred so that the group term is the time-averaged difference, without the AR1 term; group term with Satterthwaite df; pointwise 95% bands from the fixed-effect covariance. R is not available in the runner.',
  'The readings of a divergence give different outcomes. Reading (i), the group term, is adopted, since it is the quantity the Source Data Table reports ("p value (group)") and the bands of reading (ii) are too narrow without the AR1 term.',
  'Weights from non-reach reading (b) of fig7a-reach-decoding-accurate, under the claim''s seed only.'.replace("''","'")])
O['fig7c-cluster-weights-diverge']=o
o=O['supp6a-weight-variability-no-difference']
o['notes']='The SD across folds of the cluster weights, averaged over time and clusters, does not differ at any age (smallest BH p 0.45 under non-reach reading (b), 0.11 under reading (a)).'
o['deviations']=['Run under the claim''s seed only (time limit); Satterthwaite df.'.replace("''","'")]
r['outcomes']=[O[o['claim']] for o in r['outcomes']]
# findings updates (keep order)
F=r['findings']
assert F[4]['statement'].startswith('Question for the authors. Which SD')
F[4]['statement']='Question for the authors. Which SD does the event threshold use ("more than 2 standard deviations (SD) from the baseline", Methods, Ca2+ events detection), and with which MAD cut-off were outliers removed? The noise SD of the raw trace and the SD of the baseline-subtracted trace give 3.5 and 1.5 events/min in control mice at 14 weeks, against the paper''s 2.2, and different outcomes for Supp. Fig. 2B-C; this attempt adopted the SD of the trace and 3 scaled MADs. The event detection code was not found in the public Inscopix repositories.'.replace("''","'")
assert F[5]['statement'].startswith('Question for the authors. Which statistic')
F[5]['statement']='The Methods do not say which statistic the IDEAS peri-event workflow compares with its shuffles, or how the shuffles are made. The workflow''s public source (github.com/inscopix/ideas-neural-circuit-analysis) settles it, the post-minus-pre difference against circular shifts of the event train, and gives the paper''s proportions (control 57 to 64%, MitoPark 78 to 87%); the mean over the window would give no group difference at 14 weeks. Stating the statistic, or citing the source, would let readers repeat Fig. 4 and 5.'.replace("''","'")
assert F[6]['statement'].startswith('Question for the authors. From which periods')
F[6]['statement']='Question for the authors. From which periods were the non-reach segments of the logistic regression drawn ("periods without reaching", Methods, Binomial logistic regression), the non-reach epochs of at least 30 s or any time outside the windows of reaches? Under the first, 19 sessions cannot supply as many segments as reaches and two group means fall below 0.5; under the second all means are 0.53 to 0.64. This attempt adopted the second. Neither gives the Source Data''s balanced accuracies of 0.75 to 0.83.'.replace("''","'")
yaml.safe_dump(r, open(p,'w'), sort_keys=False, width=100, allow_unicode=True)
print('ok')
PYEOF
python $TMPDIR/ed/rec.py && git diff --stat attempts/
```

```
ok
 attempts/chehade-2026-01.yaml | 594 +++++++++++++++++++++++-------------------
 1 file changed, 320 insertions(+), 274 deletions(-)
```

**Agent calls Bash**

```bash
sed -i 's/Means are 40 to 53% (control) and 45 to 65% (MitoPark)/Means are 39 to 53% (control) and 43 to 65% (MitoPark)/' attempts/chehade-2026-01.yaml; grep -n "Wald" attempts/chehade-2026-01.yaml; grep -n "Means are 39" attempts/chehade-2026-01.yaml
```

```
427:    readings, all p <= 0.0046. Means are 39 to 53% (control) and 43 to 65% (MitoPark). The group effect
```

**Agent**

Now the verifications block for round 1.

**Agent calls Bash**

```bash
cat > $TMPDIR/ed/ver.py <<'PYEOF'
import yaml
p='attempts/chehade-2026-01.yaml'
r=yaml.safe_load(open(p))
T=lambda s: s.replace("''","'")
res=[
('fig1-14wk-similar',True,'blocked','Neither the DANDI files nor the Zenodo versions hold every reach with its outcome (cells 9, 10, 20). The CSp cohort''s total reach counts could be tested; the notebook prints their means (cell 20) but fits no model. (Problem 9) The CSp-cohort reach counts were not modelled, although that half of the claims is testable.',
 'The fig1 cell now fits n_reach ~ group * age + (1 | mouse) on the CSp cohort (14 weeks BH p = 0.32; 18 and 20 weeks BH p = 0.18, ratios 0.22 and 0.27). The outcome stays blocked, since the claims need both measures in both cohorts.'),
('fig1-reaching-declines',True,'blocked','Same as fig1-14wk-similar. The success rate cannot be tested. The reach-count half could be tested on the CSp cohort only, with 3 MitoPark mice at 20 weeks.',
 'As fig1-14wk-similar; the notes give the modelled reach counts.'),
('fig2jk-rusboost-decodes-reaches',True,'reproduced','Real F1 beats shuffled F1 in all 8 contrasts (BH p about 0) under both shuffles, and in the CSp-only check (cell 22). MitoPark F1 is 0.20 to 0.31, below the paper''s 0.38 to 0.45; the criterion does not test this. (Problem 12) A random frame-level holdout leaks through autocorrelation; it follows rusboost.m as the criterion requires.',
 'No change of outcome. The contrasts now use Satterthwaite df (8 of 8, BH p < 0.0001); the notes mention the frame-level holdout.'),
('fig2m-reach-epoch-duration',True,'reproduced','Mean duration BH p 0.107, 1e-4, <1e-5, <1e-5. The MitoPark/control ratio falls from 0.51 to 0.13. Total duration and the CSp-only check agree (cell 24).',
 'No change of outcome. With Satterthwaite df the 16-week BH p is 0.00024 and the CSp-only check 0.042, 0.0005, 0.015.'),
('fig2n-nonreach-event-frequency',True,'not_reproduced','At the main MAD 3 cut-off, the noise-SD events give a group effect p = 0.091. The trace-SD events give p = 0.0007, but the reductions (9.4, 9.5, 6.4, 15.9%) are all outside tolerance (cell 27). Only the trace-SD, MAD 2.5 variant would be partial (2 of 4). The model-estimated percentage reading was never run. (Problem 1) Percentages are only computed as raw per-cell means. (Problem 7) The noise-SD against trace-SD choice is the author''s and flips fig2n''s group effect; noise_sd underestimates the SD of white noise by the square root of ln 2, and that SD, taken from the raw trace, is applied to the smoothed trace.',
 'Added the model-estimated reductions (emmeans of the group by age model, and of the additive model as a variant); none meets the rule at 3 MADs. The noise SD is now CaImAn''s GetSn (Welch PSD, median), which the IDEAS deconvolution calls; it returns 1.99 for white noise of SD 2. With it the group effect is p = 0.080. The interaction is tested with a Satterthwaite F test. Outcome unchanged; the notes say that the trace SD at 2.5 MADs and the additive model''s means would be partial.'),
('fig2o-reach-event-frequency',True,'not_reproduced','Noise-SD: group p = 0.15. Trace-SD: p = 3e-11, but at every cut-off only the 14-week reduction is in tolerance; 18 weeks gives 53 to 61% against 20% (cell 28). (Problem 10) Under trace-SD the interaction is significant (p = 3e-5), yet the additive group effect is still reported, against the criterion.',
 'When the interaction is significant the group effect is now read from the age contrasts of the full model (trace SD, significant at 18 and 20 weeks only); model-estimated reductions added. Outcome unchanged.'),
('supp2bc-event-auc-unchanged',True,'reproduced','Trace-SD: 0 significant contrasts in both epoch types. Noise-SD: 20 weeks non-reach BH p = 0.029 and 18 weeks reach p = 0.011, both borderline under Wald z (cell 29). The rule "adopt the literal reading where they disagree" is the author''s own (Problem 7).',
 'With Satterthwaite df and the corrected noise SD the noise-SD contrasts are BH p = 0.038 and 0.0004, so the readings still disagree. The trace SD stays adopted, now on a stated basis: the Methods apply the detection to the denoised traces, from which the deconvolution has removed the noise, so the SD available on that trace is its own. Outcome unchanged, marked assumed.'),
('fig3cg-nonreach-subtypes-unchanged',True,'reproduced','0 of 8 contrasts significant under all 6 SD by MAD variants (cell 30).','No change of outcome; smallest BH p now 0.15 (noise SD) and 0.18 (trace SD).'),
('fig3d-csp-reach-frequency-declines',True,'not_reproduced','Noise-SD: no age significant, reductions 4.7, 19.2, 35.6%. Trace-SD: the 14-week contrast is significant (p = 0.029) and 20 weeks goes the wrong way (-6%) (cell 31).',
 'Model-estimated reductions added. With the corrected noise SD the 20-week contrast is significant (BH p = 0.0047) and the reductions are 6.9, 26.9 and 55.3%; 18 weeks is not significant. Outcome unchanged.'),
('fig3h-it-reach-frequency-unchanged',True,'reproduced','0 IT contrasts significant under all variants (cell 32).','No change.'),
('supp2dg-subtype-auc-unchanged',True,'reproduced','At most one significant age per cell type and epoch (CSp reach, 18 weeks, noise-SD) (cell 33).','No change; that contrast is now BH p = 0.022.'),
('supp3-pairwise-correlation-unchanged',True,'blocked','qgam was not run. The traces needed for the correlations are in hand and the correlations were not even computed. (Problem 8) R with mgcv or qgam, or a GAM without AR1 as a stated deviation, would have allowed a test.',
 'The correlations are now computed (raw traces of tdTomato-labelled cells, longest reach and non-reach epochs) and tested with a stated two-stage substitute (session quantiles in a mixed model with Satterthwaite df). Outcome changed from blocked to reproduced, assumed: under reading (b) no test is significant; uncorrected, three IT tests have p < 0.05.'),
('fig4d-fewer-modulated-pyramidal',True,'reproduced','Under (b): control non-modulated 57.8 to 65.3%, MitoPark 78.4 to 87.1%, all chi-square p < 1e-14; the chi-square values are close to the paper''s. Under (a): MitoPark 62.9% at 14 weeks, chi-square p = 0.51 and 0.20 at 14 and 20 weeks, so it fails (cell 35). (Problem 2) Cell 34 calls peri-event reading (a) "main", but the claims file leaves (a) and (b) open; dependent claims must be judged under the reading that fig4d uses.',
 'The IDEAS peri-event source is public (github.com/inscopix/ideas-neural-circuit-analysis); the classification now follows it (post minus pre, circular shifts of the event train), as the claims file says that source settles the reading. Control 57.1 to 64.2%, MitoPark 77.5 to 87.0%. All dependent claims use these categories, and the notebook text no longer calls (a) the main reading. Outcome unchanged; no longer marked assumed.'),
('fig4e-up-modulation-magnitude',True,'reproduced','With (b) categories: 18 and 20 weeks BH p = 0.0007 and 0.005 (magnitude a), 0.0001 and 0.004 (magnitude b). Not with (a) categories (cell 36). (Problem 6) Magnitudes work on 5-frame-smoothed raw CNMF-E traces, not on dF/F; a difference in trace scale would bias the log-scale contrasts.',
 'Now on the IDEAS categories (BH p 0.0027 and 0.0083). The data check shows the traces are scaled to unit noise SD (median 0.99 in every cohort, group and recording year), and magnitudes divided by each cell''s noise SD are a variant (0.0031 and 0.0096). The docstring no longer says dF/F. Outcome unchanged.'),
('fig4f-down-modulation-magnitude',True,'partially_reproduced','(b) categories, magnitude (a): significant at 16 (0.026) and 18 weeks (0.0003); 14 weeks 0.09, 20 weeks 0.055 (cell 37). The 16-week value is borderline under Wald z (Problem 3).',
 'With the IDEAS categories and Satterthwaite df, 16, 18 and 20 weeks are significant (BH p 0.026, 0.0003, 0.033), three of four ages. Outcome unchanged; the notes give magnitude reading (b), which would be not reproduced.'),
('fig4g-up-variability',True,'not_reproduced','With (b) categories, the reading under which fig4d holds: 18 and 20 weeks BH p = 0.21 and 0.099. With (a) categories it would be reproduced (0.0065, 0.027) (cell 38).',
 'With the IDEAS categories BH p 0.18 at 18 and 20 weeks. Outcome unchanged.'),
('fig4h-down-variability',True,'not_reproduced','(b) categories: 16 and 18 weeks BH p = 0.24. (a) categories: significant at 18 and 20 weeks but with MitoPark lower (cell 39).','With the IDEAS categories BH p 0.27 and 0.20. Outcome unchanged.'),
('fig4l-csp-fewer-modulated',True,'reproduced','Control pooled 52.1%. MitoPark is higher at every age, with chi-square p <= 0.0007; the per-age control values match the Source Data. MitoPark at 18 and 20 weeks (83 to 84%) is above 14 and 16 weeks (74 to 75%) (cell 40). Fails under (a).',
 'With the IDEAS categories control pooled 52.2%, chi-square p <= 0.00069, 83.8% against 74.7%. Outcome unchanged.'),
('supp4-csp-modulation-magnitude-ns',True,'reproduced','0 significant contrasts in every reading (cell 41).','With the IDEAS categories, 0 under magnitude reading (a); magnitude reading (b) now has one (BH p = 0.046), stated in the notes. Outcome unchanged, as reading (a) is the claims file''s main one.'),
('supp4-csp-variability-not-robust',True,'reproduced','(b) categories: one significant contrast in total (16 weeks, down), which meets reading (b) of the claim and fails (a) (cell 42).','With the IDEAS categories the same single contrast (BH p = 0.045). Outcome unchanged.'),
('fig5-stable-csp-fraction',True,'blocked','No registration or footprints anywhere. DANDI holds 103 NWB files (593 GB) of OnePhotonSeries only. Re-segmenting would be too_large. (C) Whether the Source Data sheets Fig5.C and 5.D list cell names per session; if they do, the paper''s registration could be combined with the notebook''s own categories to test fig5 in part.',
 'The sheets list the tracked cells by name per session. A new cell prints their headers and puts this attempt''s categories on the paper''s tracked cells as a variant (control 4.8% up and 7.5% down, MitoPark 0). The outcome stays blocked: the registration is the paper''s result and is not in the data.'),
('fig5-fleiss-kappa',True,'blocked','Same as fig5-stable-csp-fraction.','As fig5-stable-csp-fraction; the variant gives Fleiss kappa 0.204 (control) and 0.118 (MitoPark).'),
('fig6-seven-functional-clusters',False,'partially_reproduced','With the claim seed the silhouette peaks at K = 7 (0.3590), but K = 5 is 0.3582, and 3 of the 4 other seeds peak at K = 5. ARI stability is 0.61 to 0.73 (cell 44).',
 'Kept as reproduced, marked seed sensitive. The protocol takes the outcome under the claim''s own seed, where the maximum is at K = 7, and marks it seed_sensitive when the other seeds differ; the notes give the K = 5 result under three of the four other seeds. The disagreement is recorded.'),
('supp5e-cluster-modulation-overlap',True,'reproduced','Readings (a) and (b) hold in both groups and every cluster has non-modulated cells, with (b) categories; reading (a) also holds with (a) categories (cell 45).','Same with the IDEAS categories. No change.'),
('fig6fi-cluster-proportions',True,'partially_reproduced','Exactly clusters 1, 2, 3 and 6 differ at 20 weeks. The consistency part fails: 0 significant age pairs in both groups (cell 46).','No change.'),
('fig7a-reach-decoding-accurate',True,'partially_reproduced','Group means are 0.46 to 0.64 against the paper''s 0.75 to 0.83. Only non-reach reading (b) keeps every mean above 0.5; reading (a) has MitoPark at 18 weeks at 0.457 (cell 48). (Problem 5) forbid = reach_seg excludes only the windows around isolated reaches, so non-reach segments can contain non-isolated reaches.',
 'Non-reach segments now avoid the 2-s window of every reach in both readings. Under (b) the means are 0.535 to 0.639; under (a) two means fall below 0.5. The notebook lists the sessions without a reach file and those dropped by each reading with their reach and window counts. Outcome unchanged.'),
('fig7a-accuracy-no-group-difference',False,'partially_reproduced','No difference under 3 of 4 readings. Reading (a) with exclusion by session has 14 weeks at BH p = 0.016 (cell 49). The decoder sits near chance, so the absence says little. (Problem 3) Wald z tests are anti-conservative with 5 to 14 mice per cell.',
 'Kept as reproduced. With the corrected non-reach segments and Satterthwaite df no contrast is significant under any of the four readings (smallest BH p 0.40), so the readings no longer disagree. The disagreement is recorded; round 2 can review the new numbers.'),
('fig7b-more-pcs-for-85-percent',True,'reproduced','The group effect has MitoPark higher by 11.7 to 14.6 points, p <= 7e-4, under every reading (cell 50).','No change of outcome; with Satterthwaite df p <= 0.0046.'),
('fig7c-cluster-weights-diverge',True,'blocked','The weights are already computed. Only R mgcv is missing. (Problem 8) A GAM without AR1 as a stated deviation would have allowed a test.',
 'Tested with a stated substitute (regression splines in a mixed model with a random intercept for mouse, no AR1). Outcome changed from blocked to not_reproduced, assumed: under reading (i) no cluster diverges with normalised weights; reading (ii) meets the criterion with normalised weights but its bands are too narrow without AR1.'),
('supp6a-weight-variability-no-difference',True,'reproduced','0 significant contrasts under both readings (cell 51).','No change.'),
('supp1i-striatal-th-loss',True,'blocked','TH images are only on Zenodo, not in DANDI (confirmed). The protocol''s fixed 150 x 150 ROI would allow an attempt.',
 'Kept as blocked, not_runnable. The images are the paper''s own data on Zenodo (data elsewhere), so data_missing does not apply; placing the rectangles in the striatum and cortex of each section by anatomy was not done in the time of this run.'),
('supp1df-lens-position-matched',True,'blocked','The registration images are only in Zenodo 24798336.','Kept as blocked, not_runnable: the images are public, and the atlas registration (QuickNII, VisuAlign) is interactive.'),
]
r['verifications']=[dict(date='2026-12-13', kind='agent', by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
  reviewed='Round 1. The first executed notebook with the conclusion cells and the summary removed, the helper module chehade.py and the claims file, with the paper''s full text. The verifier tested bh, isolated, epochs, detect_events, peri_classify, noise_sd and logistic_session on synthetic inputs and checked the DANDI asset list for the blocked claims. It had no attempt record. Its report is transcripts/chehade-2026/verifier-1-report.md.'.replace("''","'"),
  results=[dict(claim=c, agrees=a, outcome=o, reason=T(rs), response=T(rp)) for c,a,o,rs,rp in res])]
assert len(res)==32 and {x[0] for x in res}=={o['claim'] for o in r['outcomes']}
yaml.safe_dump(r, open(p,'w'), sort_keys=False, width=100, allow_unicode=True)
print('ok')
PYEOF
python $TMPDIR/ed/ver.py && python tools/entry.py check entries/chehade-2026 2>&1 | tail -20
```

```
ok
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
0 error(s)
```

**Agent calls Bash**

```bash
date -u; python - <<'EOF'
import json, hashlib
p='entries/chehade-2026/reproduce_chehade_2026.ipynb'
nb=json.load(open(p))
print(nb['nbformat'], nb['nbformat_minor'], sum('id' in c for c in nb['cells']), len(nb['cells']))
seen=set(c.get('id') for c in nb['cells'])
for i,c in enumerate(nb['cells']):
    if 'id' not in c and nb['nbformat_minor']>=5:
        h=hashlib.sha1((''.join(c['source'])+str(i)).encode()).hexdigest()[:8]
        c['id']=h
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
EOF
```

```
Sun Dec 13 02:26:36 UTC 2026
4 5 79 89
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
p='entries/chehade-2026/reproduce_chehade_2026.ipynb'
nb=json.load(open(p)); cells=nb['cells']
src=lambda i: ''.join(cells[i]['source'])
def setsrc(i,s): cells[i]['source']=s.strip('\n').splitlines(keepends=True)
for i,c in enumerate(cells):
    s=src(i)
    if s.startswith('## Ca2+ event frequency and AUC'):
        setsrc(i,'''## Ca2+ event frequency and AUC (fig2n, fig2o, supp2bc, fig3cg, fig3d, fig3h, supp2dg)

Events by the IDEAS rule on the raw CNMF-E traces (helper `detect_events`), with the 2-SD threshold
under both readings: the noise SD of the trace (CaImAn GetSn, as the IDEAS deconvolution) and the SD
of the baseline-subtracted trace, which is adopted where the two disagree. Outliers removed by 3
scaled MADs within each group and age (2.5 and 3.5 as variants). Percent reduction = 100 x (1 -
MitoPark mean / control mean), from per-cell means and from the model's estimated means (claims
file, opening comment). Mixed models by REML with Satterthwaite df (helper `LMM`).''')
    if s.startswith('## fig1-14wk-similar'):
        setsrc(i, s.replace('''The cell below shows what can be computed: the CSp cohort's reach counts and
the success share among the newest version's labelled reaches.''','''The cell below shows what can be computed: the CSp cohort's reach counts, with the paper's model
for them, and the success share among the newest version's labelled reaches.'''))
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
EOF
grep -c "with the paper's model" entries/chehade-2026/reproduce_chehade_2026.ipynb
```

```
1
```

**Agent calls Bash**

```bash
time python tools/entry.py all entries/chehade-2026 2>&1 | grep -v MissingIDField | grep -v "_validate(" | tail -8; date -u
```

```
Installed kernelspec registry-chehade-2026 in executed/chehade-2026/.venv/share/jupyter/kernels/registry-chehade-2026
0 error(s)
pass  reproduce_chehade_2026.ipynb  (1701 s)

real	28m31.622s
user	36m27.671s
sys	0m52.966s
Sun Dec 13 02:55:20 UTC 2026
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
nb=json.load(open('executed/chehade-2026/reproduce_chehade_2026.ipynb'))
def out(c): return ''.join(''.join(o.get('text','')) for o in c.get('outputs',[]))
errs=[c for c in nb['cells'] if any(o.get('output_type')=='error' for o in c.get('outputs',[]))]
print("errors:", len(errs))
for c in nb['cells']:
    t=c['metadata'].get('tags') or []
    s=''.join(c['source'])
    if s.startswith('# Scale') or 'claim:fig1-14wk-similar' in t or 'claim:supp3-pairwise-correlation-unchanged' in t or 'claim:fig7a-reach-decoding-accurate' in t:
        print('=====',t); print(out(c)[:2500])
    if s.startswith('print("mixed models with'):
        print(out(c))
EOF
```

```
errors: 0
===== []
                  median                     noise_sd                    
                  median    min    max count   median    min    max count
cohort group year                                                        
CSp    ctl   2023  0.195 -0.064  0.428    10    0.990  0.986  0.997    10
             2024  0.245 -0.039  0.471     4    0.991  0.987  0.998     4
             2025  0.474  0.263  0.630     9    0.988  0.980  0.994     9
       mp    2023  0.076 -0.067  0.351    10    0.990  0.981  1.002    10
             2024  0.054  0.017  0.159     4    0.994  0.993  0.995     4
             2025  0.470 -0.219  0.889    10    0.985  0.973  0.988    10
IT     ctl   2023  0.006 -0.241  1.798    28    0.993  0.963  1.003    28
       mp    2023 -0.090 -0.427  0.385    21    0.992  0.968  1.001    21
per-cell noise SD over all cells: quantiles 1, 50, 99%: [0.801 0.99  1.036]

===== ['claim:fig1-14wk-similar', 'claim:fig1-reaching-declines']
total reaches, CSp cohort (record 20213678):
                mean                                     count         
age               14          16          18          20    14 16 18 20
group                                                                  
[... 84 more lines not kept]
```

**Agent calls Bash**

```bash
git status --short | head; python tools/entry.py check entries/chehade-2026 2>&1 | tail -1; date -u
```

```
M attempts/chehade-2026-01.yaml
 M entries/chehade-2026/README.md
 M entries/chehade-2026/chehade.py
 M entries/chehade-2026/entry.yaml
 M entries/chehade-2026/reproduce_chehade_2026.ipynb
 M entries/chehade-2026/requirements.in
 M entries/chehade-2026/requirements.lock.txt
 M tools/build_site.py
 M tools/site_assets/app.css
?? .bash_profile
0 error(s)
Sun Dec 13 02:55:38 UTC 2026
```

**Agent**

I've addressed every point in round 1 and re-run the entry with `python tools/entry.py all entries/chehade-2026`. The check reports 0 errors, the notebook passes in 28 min, and every conclusion matches the new numbers. Nothing is committed.

**What changed in the outcomes**
- **supp3-pairwise-correlation-unchanged**: blocked → reproduced (assumed). The correlations are now computed and tested with a stated stand-in for the paper's R qgam model: each session's correlation quantiles go into a mixed model. Under the corrected reading (b) no test is significant. Uncorrected, three IT tests have p < 0.05.
- **fig7c-cluster-weights-diverge**: blocked → not reproduced (assumed). The stand-in for the R mgcv model is spline curves in a mixed model, without the AR1 term. Under reading (i), the group term, no cluster diverges with normalised weights. Reading (ii), the pointwise band, would meet the criterion. I adopted (i) because it is what the Source Data reports, and because without AR1 the bands are too narrow: they flag 2 clusters at 14 weeks, where the paper finds none.
- **"assumed" removed** from fig4d through supp4, supp5e and fig7a-accuracy-no-group-difference. The other outcomes are unchanged.
- **Two disagreements kept and recorded:**
  - fig6: I kept "reproduced, seed sensitive". The protocol takes the outcome under the claim's own seed; the verifier would give partially reproduced.
  - fig7a-accuracy-no-group-difference: I kept "reproduced". After the fixes no reading has a significant contrast (smallest BH p 0.40); the verifier would give partially reproduced.

**What I added or corrected**
- **Peri-event classification**: the source of the paper's peri-event tool (Inscopix IDEAS) is public on GitHub. It compares the post-minus-pre difference against circular shifts of the event train, and the classification now follows it. This gives the paper's proportions: control 57–64%, MitoPark 78–87%. All dependent claims use these categories, and the notebook no longer calls reading (a) the main one.
- **Statistics**: I replaced the Wald z tests with my own REML fit plus Satterthwaite df, the closest to the paper's Kenward-Roger df without R. It matches statsmodels exactly on simulated data and gives a 5% false-positive rate. Fits with a variance at zero are kept and counted (28), not silently refitted.
- **Noise SD**: now CaImAn's GetSn, which the IDEAS denoising step calls; it returns 1.99 for white noise of SD 2. The trace-SD reading is adopted only where the two readings disagree (supp2bc), on a stated basis: the Methods apply detection to denoised traces, so the SD available is the trace's own.
- **fig2n, fig2o, fig3d**: added percentage reductions from the model's estimated means. For fig2o, when the interaction is significant the group effect is now read from the age contrasts.
- **Logistic regression**: non-reach segments now avoid the window around every reach, not just isolated ones. The notebook lists dropped sessions with their reach and window counts, and the 7 sessions with no reach file.
- **Trace scale**: the deposited traces turn out to be scaled to unit noise (median noise SD 0.99 in every cohort, group and year). Magnitudes divided by noise SD are shown as a variant.
- **fig1**: the CSp cohort's reach counts are now modelled (14-week BH p = 0.32).
- **fig5**: the Source Data sheets list the tracked cells by name. Putting my categories on them gives 4.8% up and 7.5% down in controls and 0 in MitoPark mice, with Fleiss kappa 0.204 and 0.118. This is shown as a variant only.
- **Record**: round-1 `verifications` added, with the verifier's reasons and my responses. Findings keep their order: findings 5–7 were reworded with the new numbers, finding 6 now says the IDEAS source settles the question, and none was added. `patsy` was added to `requirements.in` and the environment re-locked (same versions).

**What I did not do, and why**
- **No questions file**: the report names no place where the claims file misreads the paper.
- **supp1i and supp1df stay blocked as not_runnable**, with the verifier's data_missing view recorded. The images are the paper's own Zenodo data, so data_missing does not apply. Placing the TH rectangles by anatomy, and the interactive atlas registration, were not done.
- **One seed only** for RUSBoost and the logistic regression, as before.
- **Event-detection source**: I searched the public Inscopix repositories and did not find it.
- **README**: it still says the notebook takes about 25 minutes; the run took 28.

The uncommitted changes to `tools/build_site.py`, `tools/site_assets/app.css` and the untracked `.bash_profile` were there before this run; I left them alone.

## End of run

78 turns, 111 minutes, $7.50 at API prices, result: success.
