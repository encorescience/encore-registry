# xiao-2024 · claims · run 48234471753

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls; ls paper claims tools; grep -n "^#" docs/protocol.md
```

```
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
paper
papers
pnpm-lock.yaml
protocol.lock
questions
[... 508 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 200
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
[... 180 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
cd  wc -l paper/*.txt; head -30 paper/*.txt; ls papers/datasets/ | grep xiao; cat papers/datasets/xiao-2024.yaml 2>/dev/null; ls targets | head; grep -rl "000628" targets entries 2>/dev/null | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41593-024-01631-5.txt",
 "offset": 30
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41593-024-01631-5.txt",
 "offset": 30,
 "limit": 130
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41593-024-01631-5.txt",
 "offset": 160,
 "limit": 170
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The full text (main, Methods, Extended Data legends) is present. Now the paper's code.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/willwx/free_viewing.git && cd free_viewing && git log -1 --format='%H %cd' && find . -type f -not -path './.git/*' | head -100 && cat README* | head -80
```

```
8b0c4af8e93d2855696dd46644ba107660038ae3 Wed Mar 12 22:38:28 2025 -0400
./test_results/log_2d_rsc_1pt-Pa210201.ipynb
./test_results/fix1/log_5a_vision_model-Pa210201.ipynb
./test_results/fix1/Pa210201.h5
./test_results/log_3a_trial_level_sc-Pa210201.ipynb
./test_results/log_2e_rsc_precision-Pa210201.ipynb
./test_results/log_6a_model_perf_map-Pa210201.ipynb
./test_results/Pa210201.h5
./test_results/log_0a_shared_processing-Pa210201.ipynb
./test_results/maps_fix/log_6a_model_perf_map-Pa210201.ipynb
./test_results/maps_fix/Pa210201.h5
./test_results/maps_fix/log_6b_feat_corr_map-Pa210201.ipynb
./test_results/log_1b_face_specific_match_control-Pa210201.ipynb
./test_results/log_2b_self_consistency_match_control-Pa210201.ipynb
./test_results/log_3b_trial_level_psth-Pa210201.ipynb
./test_results/log_0b_spike_density_function-Pa210201.ipynb
./test_results/log_1a_face_specific-Pa210201.ipynb
./test_results/fix0/log_5a_vision_model-Pa210201.ipynb
./test_results/fix0/Pa210201.h5
./test_results/log_6b_feat_corr_map-Pa210201.ipynb
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/free_viewing && ls Analysis Postprocessing lib db; cat run_one_sess_all_main.sh
```

```
Exit code 1
Analysis:
run_one_sess_0_preproc.sh
run_one_sess_1_fig1.sh
run_one_sess_2_fig2.sh
run_one_sess_3_fig3.sh
run_one_sess_4_fig4.sh
run_one_sess_5_fig5.sh
run_one_sess_6_fig6.sh
run_one_sess_7_fig7.sh
run_one_sess_all_main.sh
run_one_sess_hier_group.sh
script_0a_shared_processing.ipynb
script_0b_spike_density_function.ipynb
script_0c_select_fix_sacc.ipynb
script_1a_face_specific.ipynb
script_1b_face_specific_match_control.ipynb
script_2a_self_consistency.ipynb
script_2b_self_consistency_match_control.ipynb
script_2c_fix0_self_consistency.ipynb
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/free_viewing && cat > $TMPDIR/nbcode.py <<'EOF'
import json,sys
for f in sys.argv[1:]:
    nb=json.load(open(f))
    print("=====",f)
    for c in nb['cells']:
        if c['cell_type'] in('code','markdown'):
            s=''.join(c['source'])
            if s.strip(): print(('# MD: ' if c['cell_type']=='markdown' else '')+s); print('---')
EOF
cat Analysis/run_one_sess_all_main.sh Analysis/run_one_sess_0_preproc.sh Analysis/run_one_sess_3_fig3.sh; python $TMPDIR/nbcode.py Analysis/script_0a_shared_processing.ipynb Analysis/script_0c_select_fix_sacc.ipynb | head -300
```

```
mkdir -p ../test_results
./run_one_sess_0_preproc.sh
./run_one_sess_1_fig1.sh
./run_one_sess_2_fig2.sh
./run_one_sess_3_fig3.sh
./run_one_sess_4_fig4.sh
./run_one_sess_5_fig5.sh
./run_one_sess_6_fig6.sh
./run_one_sess_7_fig7.sh
./run_one_sess_hier_group.sh#!/bin/bash

SESS=Pa210201
#SESS=Pa210120  # run this sess on script 0a for the demo in Image_features/
OUT_DIR='../test_results'

script=0a_shared_processing
papermill -p sess_name ${SESS} script_${script}.ipynb "$OUT_DIR"/log_${script}-${SESS}.ipynb

script=0b_spike_density_function
papermill -p sess_name ${SESS} script_${script}.ipynb "$OUT_DIR"/log_${script}-${SESS}.ipynb
[... 321 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/free_viewing && python $TMPDIR/nbcode.py Analysis/script_0c_select_fix_sacc.ipynb Analysis/script_2d_rsc_1pt.ipynb | grep -v "^%" | head -400
```

```
===== Analysis/script_0c_select_fix_sacc.ipynb
import sys
from pathlib import Path

import h5py as h5
import numpy as np
import pandas as pd

sys.path.append('../lib')
from storage import get_storage_functions
from local_paths import preproc_dir
---
# MD: # Parameters
---
#============================================================================
# session
#============================================================================
sess_name = 'sess_name'


[... 382 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/free_viewing && wc -l lib/*.py && sed -n 1,400p lib/self_consistency.py
```

```
147 lib/cross_val_pred.py
  190 lib/crossing_point.py
   77 lib/hier_group.py
   17 lib/im_patches.py
   43 lib/local_paths.py
  150 lib/plot_utils.py
  152 lib/roi_utils.py
  415 lib/self_consistency.py
  177 lib/stats_utils.py
  147 lib/storage.py
  196 lib/summary_utils.py
 1711 total
from time import time
from typing import Optional, Union, Iterable

import numpy as np
import xarray as xr
from numba import njit, prange
from scipy.spatial.distance import pdist

[... 394 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/free_viewing && sed -n 400,420p lib/self_consistency.py; python $TMPDIR/nbcode.py "Summary/Fig 3bc - Fixation specificity.ipynb" | grep -v "^%"; cat lib/stats_utils.py | head -120
```

```
m_trial = np.abs(times[idc0] - times[idc1]) >= thres_time
            m_return &= m_trial
        pairs.append(np.array([idc0, idc1])[:, m_return])
        npairs_per_im[i] = pairs[-1].shape[1]
    try:
        pairs = np.concatenate(pairs, axis=-1).T  # shape (N, 2)
    except ValueError as e:
        if not 'need at least one array to concatenate' in str(e):
            raise
        pairs = np.empty((0, 2), dtype=np.uint64)
    if verbose:
        print(
            'return fixations:'
            f'\t{len(pairs)} pairs, {npairs_per_im.mean():.1f} '
            f'+/- {npairs_per_im.std():.1f} pairs per image')
    return pairs
===== Summary/Fig 3bc - Fixation specificity.ipynb
import sys
from pathlib import Path

[... 321 more lines not kept]
```

**Agent**

Code read so far: preprocessing, fixation selection, self-consistency library, Fig 3b/c summary. Next the face and latency analyses.

**Agent calls Bash**

```bash
cd $TMPDIR/free_viewing && ls db/unit_sel db/ROIs | head -30; python $TMPDIR/nbcode.py "Summary/Fig 2b - Face selectivity.ipynb" | grep -v "^%" | head -150
```

```
db/ROIs:
Stimuli

db/unit_sel:
fixation_selective.csv.gz
visually_selective.csv.gz
===== Summary/Fig 2b - Face selectivity.ipynb
import ast
import sys
from pathlib import Path

import h5py as h5
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy.stats as st
import seaborn as sns

sys.path.append('../lib')
from local_paths import mplstyle_path, analysis_dir, database_dir
[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/free_viewing && python $TMPDIR/nbcode.py Analysis/script_1a_face_specific.ipynb | grep -v "^%" | sed -n 1,400p | cut -c1-200
```

```
===== Analysis/script_1a_face_specific.ipynb
import sys
from pathlib import Path

import h5py as h5
import numpy as np
import pandas as pd
import scipy.stats as st
import xarray as xr
from tqdm import tqdm

sys.path.append('../lib')
from local_paths import preproc_dir, analysis_dir, database_dir
from storage import get_storage_functions
from hier_group import unpack_hier_names
import roi_utils
---
# MD: # Parameters
---
#============================================================================
[... 381 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/free_viewing && python $TMPDIR/nbcode.py Analysis/script_1a_face_specific.ipynb | grep -v "^%" | sed -n 400,700p | cut -c1-200; head -3 <(zcat db/per_unit_rf.csv.gz); head -3 <(zcat db/per_unit_latency-fix_on.csv.gz); zcat db/units.csv.gz | head -3; zcat db/units.csv.gz | wc -l; zcat db/unit_sel/visually_selective.csv.gz | wc -l
```

```
else:
            pvals = np.abs(h0s) >= np.abs(h1)

        isvalid = np.broadcast_to(~pvals.mask, pvals.shape)
        pvals = pvals.mean(0).filled(np.nan)
        pvals_floor = 1/(isvalid.sum(0)+1)
        pvals = np.clip(pvals, pvals_floor, None)

        pvalss.append(pvals)

    return pvalss
---
n_neur = unit_names.size
ts = np.arange(-t_pre, t_post+t_step/10, t_step)

f01_fn_nfix = np.empty((2, 2, n_neur), dtype=int)
f01_fsi = np.full((2, n_neur), np.nan, dtype=np.float32)
f01_fs_pvals = np.full((len(stat_tests_fix), 2, n_neur), np.nan)
f0v1_fsi_pvals = np.full((len(stat_tests_fsi), n_neur), np.nan)
f01_fn_psths_mean_std = np.empty((2, 2, 2, ts.size, n_neur), dtype=sdf.dtype)
[... 293 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/free_viewing && for f in "Summary/Fig 2ce, x1 - Face-selective PSTHs.ipynb" "Summary/Fig 5c - Latency comparison.ipynb" "Summary/Fig 5ab - Latency distribution.ipynb"; do python $TMPDIR/nbcode.py "$f" | grep -v "^%" | grep -v -E "^\s*(ax\.|plt\.|jg\.|sns\.|kw|xl|yl)" | cut -c1-180 | head -170; done
```

```
===== Summary/Fig 2ce, x1 - Face-selective PSTHs.ipynb
import sys
from pathlib import Path

import h5py as h5
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

sys.path.append('../lib')
from local_paths import analysis_dir, mplstyle_path
from summary_utils import verified_update, annotate_unit_df, select_units, summarize_results_per_region
from plot_utils import plot_region_tests, annotate_per_region_axes
---
---
# MD: # Parameters
---
analysis_name = 'face_specific'
results_dir = analysis_dir + analysis_name
[... 436 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/free_viewing && ls -R Postprocessing | head -30; for f in "Summary/Fig 3h - RSC by region.ipynb" "Summary/Fig 4a - RSC precision.ipynb" "Summary/Fig 4c, x3 - Trial-level SC.ipynb" "Summary/Fig 6b - Model fit.ipynb" "Summary/Fig 6f - RF cons by region.ipynb" "Summary/Fig 7cd - MAS match control.ipynb" "Summary/Fig 5hi - RSC neuron-level stats.ipynb" "Summary/Fig 5ef - Face-specific match control and neuron stats.ipynb" "Summary/Fig 1cde - Behavior Stats.ipynb"; do python - "$f" <<'EOF'
import json,sys
nb=json.load(open(sys.argv[1]))
print("=====",sys.argv[1])
cells=[''.join(c['source']) for c in nb['cells'] if c['cell_type']=='code']
for s in cells:
    if any(k in s for k in ('# statistics','stat_tests','unit_sel_path','fdr','alternative','spread_type =','min_','thres')) and len(s)<2500:
        print(s[:1500]); print('---')
EOF
done 2>&1 | cut -c1-200 | head -400
```

```
Postprocessing:
Latency
RF

Postprocessing/Latency:
Impute latency.ipynb
Log - Impute latency - Hier.ipynb
Log - Impute latency.ipynb
Log - Summarize latency - Fix on, more.ipynb
Log - Summarize latency - Fix on.ipynb
Log - Summarize latency - Stim on.ipynb
Summarize latency.ipynb
impute_latency.sh
summarize_latency.sh
summary

Postprocessing/Latency/summary:
fix_on_latency-array_level.csv.gz
fix_on_latency-more.csv.gz
fix_on_latency.csv.gz
[... 410 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/free_viewing && grep -n "def \|hier_perm_test\|fdr\|alternative\|exclude_rare\|0.05\|frac" lib/summary_utils.py | head -40; python $TMPDIR/nbcode.py Analysis/script_2a_self_consistency.ipynb | sed -n '/# Parameters/,/# Check/p' | head -80; python $TMPDIR/nbcode.py "Summary/Fig 1cde - Behavior Stats.ipynb" | grep -v "^\s*ax\." | head -120 | cut -c1-180
```

```
7:from stats_utils import hier_center_boots, hier_perm_test, fdr_correction
14:def verified_update(ori, new):
23:def annotate_unit_df(unit_df, annot_path=annot_path):
35:def select_units(
39:        exclude_rare_subjects_per_region=0.05,
51:    exclude_rare_subjects_per_region:
54:        this fraction of median units
87:    if exclude_rare_subjects_per_region:
93:        excl_reg_subjs_ = cts[cts['Norm. units']<exclude_rare_subjects_per_region]
116:def tally_regions(unit_df):
120:def summarize_results_per_region(
130:        fdr_level=0.01,
141:    stat_tests: list or tuple of (cond1, cond2, alternative)
170:                perm_p, perm_p_floor = hier_perm_test(
178:        reject_dict, apvals_dict = fdr_correction(pvals_dict, q=fdr_level)
189:        'fdr_level': fdr_level,
===== Summary/Fig 1cde - Behavior Stats.ipynb
import sys
from pathlib import Path

[... 118 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/free_viewing && python $TMPDIR/nbcode.py Analysis/script_2a_self_consistency.ipynb | sed -n 1,140p | grep -v "^import\|^from\|^sys" | cut -c1-180; python $TMPDIR/nbcode.py Analysis/script_2a_self_consistency.ipynb | grep -n -i "min_sep\|decorr" | head -30
```

```
===== Analysis/script_2a_self_consistency.ipynb


    find_return_fixations, pairwise_self_consistency, \
    pairwise_self_consistency_perm_test
---
# MD: # Set parameters
---
#============================================================================
# session
#============================================================================
sess_name = 'sess_name'


#============================================================================
# response windows
#============================================================================
t_pre  = 375
t_post = 375
t_step =  10
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/free_viewing && python $TMPDIR/nbcode.py "Postprocessing/Latency/Summarize latency.ipynb" | grep -v "^%" | head -120 | cut -c1-180; cat Postprocessing/Latency/summarize_latency.sh
```

```
===== Postprocessing/Latency/Summarize latency.ipynb
import sys
from pathlib import Path

import h5py as h5
import numpy as np
import pandas as pd
import seaborn as sns

sys.path.append('../../lib')
from local_paths import analysis_dir
---
# MD: # Parameters
---
#============================================================================
# analysis type and result path
#============================================================================
# - stim onset-aligned
# analysis_name = 'stim_on'
# results_subdir = 'fix0_self_consistency_boot200-t2hh'
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json;d=json.load(open('targets/dandisets.json'))
it=d if isinstance(d,list) else d.get('dandisets',d)
for x in (it.values() if isinstance(it,dict) else it):
    if '000628' in json.dumps(x)[:300]: print(json.dumps(x,indent=1)[:3000])
"; ls questions | grep xiao; git log --oneline -3 -- claims/xiao-2024.yaml
```

```
xiao-2026.yaml
```

**Agent calls Bash**

```bash
cd  grep -o '.\{200\}000628.\{1500\}' targets/dandisets.json | head -c 3000
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd  grep -rl "000628" targets papers 2>/dev/null | head; curl -s https://api.dandiarchive.org/api/dandisets/000628/ | python -c "import json,sys;d=json.load(sys.stdin);print(d['draft_version']['name'])"; curl -s https://api.dandiarchive.org/api/dandisets/000628/versions/draft/info/ | python -c "import json,sys;d=json.load(sys.stdin)['metadata'];print(d.get('description'));print(d.get('assetsSummary',{}).get('numberOfSubjects'), d.get('assetsSummary',{}).get('numberOfFiles'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  ls schemas; grep -n -B2 -A8 "with_inputs\|with_labels" schemas/*claims* | head -60; grep -n -A12 "^### 4" docs/protocol.md | sed -n 14,60p | head -5; grep -n "with_inputs" docs/protocol.md | head
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
137-          },
138-          "data": {
139:            "description": "What the claim's test uses: the dataset alone (`dataset`, the default); the dataset with names for its own codes taken from elsewhere (`with_labels`), which counts as the dataset; the dataset with other data from elsewhere (`with_inputs`), which is counted apart; or data the paper deposited in another public archive, which the dataset does not hold (`elsewhere`), counted apart from both. Outside sources that a test uses are listed under `inputs` in the attempt.",
140-            "enum": [
141-              "dataset",
142:              "with_labels",
143:              "with_inputs",
144-              "elsewhere"
145-            ]
146-          },
147-          "where": {
148-            "description": "For a claim with data `elsewhere`: the archive and the pinned identifier of the data, e.g. 'PRIDE PXD012345' or 'Zenodo doi:10.5281/zenodo.123'.",
149-            "type": "string",
150-            "minLength": 1
151-          },
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,136p schemas/claims.schema.json | grep -n '"[a-z_]*": {' ; sed -n 150,260p schemas/claims.schema.json | grep -n '"[a-z_]*": {\|enum\|description' | cut -c1-250
```

```
12:  "properties": {
13:    "schema_version": {
16:    "dataset": {
24:      "properties": {
25:        "archive": {
30:        "id": {
35:        "doi": {
41:      "if": {
42:        "properties": {
43:          "archive": {
48:      "then": {
49:        "properties": {
50:          "id": {
56:    "paper": {
60:    "claims": {
63:      "items": {
71:        "properties": {
72:          "id": {
77:          "statement": {
82:          "source": {
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls -t claims/*.yaml | head -3; f=$(ls -t claims/*.yaml | head -1); sed -n 1,90p $f
```

```
claims/zynudheen-2026.yaml
claims/zhuang-2025.yaml
claims/zhu-2023.yaml
# Claims for Aliyam Veetil Zynudheen, Nicolaidou, Groh, Dürr, Rössler & Strube-Bloss (2026),
# Frontiers in Physiology, "Form informs function: innervation patterns of projection neurons
# correspond to response profiles of mushroom body output neurons during olfactory-visual
# integration", doi:10.3389/fphys.2026.1898182, on dandiset 002133.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record: the open access JATS text from Europe PMC (PMC13531775; main
# text, Methods, figure legends; the article carries a correction note saying the changes do not
# touch the scientific content), the text of the publisher's PDF for the displayed equations the
# JATS text lacks (the contrasts of section 2.9.4 and model Equations 1 to 10), and the
# Supplementary Material (DataSheet1.pdf; Figures S1 to S3, Tables S1 and S2). No figure page was
# opened (no renderer was available); no number below is read from a figure.
#
# Code read. None. The paper links no analysis or model code; its Data availability statement says
# the raw data "will be made available by the authors". Analysis was done in MATLAB R2022b and the
# model in MATLAB, neither published. Every method detail below is from the Methods (sections 2.9
[... 73 more lines not kept]
```

**Agent**

Paper and code read for the main analyses. Checking a few remaining code details (Fig. 1g normalization, example neuron, Fig. 5f chance level).

**Agent calls Bash**

```bash
cd $TMPDIR/free_viewing && python $TMPDIR/nbcode.py "Summary/Fig 1g - Mean PSTH.ipynb" | grep -v "^\s*ax\.\|^%" | sed -n 1,90p | cut -c1-180; python $TMPDIR/nbcode.py "Summary/Fig 3efg - Illustrate return-fixation self-consistency.ipynb" | grep -n "sess\|unit\b\|unit_name\|example" | head -15
```

```
===== Summary/Fig 1g - Mean PSTH.ipynb
import sys
from pathlib import Path

import h5py as h5
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

sys.path.append('../lib')
from local_paths import analysis_dir, mplstyle_path
from stats_utils import get_bootstrap_spread
from summary_utils import verified_update, annotate_unit_df, select_units, summarize_results_per_region, region_palette
---
plt.style.use(mplstyle_path)
---
# MD: # Parameters
---
analysis_name = 'trial_level_psth'
results_dir = analysis_dir + analysis_name
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/free_viewing && python $TMPDIR/nbcode.py "Summary/Fig 3efg - Illustrate return-fixation self-consistency.ipynb" | sed -n 15,40p; python $TMPDIR/nbcode.py "Summary/Fig 3efg - Illustrate return-fixation self-consistency.ipynb" | grep -n "t_win\|200\|pearsonr\|corrcoef" | head; python $TMPDIR/nbcode.py "Summary/Fig 5ef - Face-specific match control and neuron stats.ipynb" | grep -n -i "chance\|fdr\|alpha\|alternative\|frac\|0\.01" | head -20
```

```
from local_paths import mplstyle_path, preproc_dir, analysis_dir, database_dir
---
plt.style.use(mplstyle_path)
---
# MD: # Parameters 
---
# Session
sess_name = 'Pa200515'; unit_name = '4a'

# plot parameters
pal = palettable.cartocolors.qualitative.Bold_10.mpl_colors
max_scatter = 1000

# unit selection
unit_sel_path = database_dir + 'unit_sel/visually_selective.csv.gz'

# Image for illustration
example_image_name = 'a80e4aaa9bc840d1c96607e2e29e3cd5.jpg'
---
# MD: # Load data
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/free_viewing && python $TMPDIR/nbcode.py "Summary/Fig 5ef - Face-specific match control and neuron stats.ipynb" | sed -n 195,270p | grep -v "^\s*ax\.set\|spines" | cut -c1-160; python $TMPDIR/nbcode.py "Summary/Fig 5ef - Face-specific match control and neuron stats.ipynb" | sed -n 15,45p
```

```
ns_per_region=summary['two-level_nunit'],
    conds=[],
    palette=cond_palette,
    region_labels=tuple(f'M{i+1}' for i in range(3)),
    show_num_subj=False,
    h=.85)

print('center/spread estimate:', spread_type)

if 'match_control' in analysis_name:
    plt.savefig('plots/fig5e.png')
---
# MD: # Per-unit stat tests
---
# MD: ## Correct for multiple comparisons
---
# apply multi-comparisons correction
reject = np.zeros(pvals.shape, dtype=bool)
apvals = np.full_like(pvals, np.nan)

[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/free_viewing && python $TMPDIR/nbcode.py Analysis/script_1b_face_specific_match_control.ipynb | grep -n "wilcoxon\|mannwhitney\|ranksums\|match_thres\|min_sep\|thres\s*=\|= *[0-9]" | head -20; python $TMPDIR/nbcode.py Analysis/script_3a_trial_level_sc.ipynb | sed -n '/Parameters/,/paths/p' | head -50
```

```
27:min_sep = 4  # for non-matched fixation
33:t_pre  = 375
34:t_post = 375
35:t_step =  10
112:save_results(group+'test_kind', 'mannwhitneyu')
146:    return_thres = f['self_consistency/config/return_criterion/return_thres'][()]
152:        v = np.sort(v, axis=1)
158:non_zeroth = fix_ords[sacc_sel[0]] != 0
252:                        if np.linalg.norm(src_other_xy - match_other_xy) < min_sep:
260:                assert (match_isaccs[matched] >= 0).all()  # not using uint because pandas doesn't play well with it
277:    kwargs = dict(mode='a', format='table', complevel=9, complib='zlib')
300:            assert not (fix_ords[src_ifixs[:,0]] == 0).any()
301:            assert not (fix_ords[match_ifixs[:,0]] == 0).any()
311:            assert (min_sep <= np.linalg.norm(src_other_xys - match_other_xys, axis=-1)).all()
382:                pvals[itest,:,usel] = st.wilcoxon(
385:                    axis=0
398:compr = dict(compression='gzip', compression_opts=9)
455:        plt.subplots_adjust(wspace=0.25)
456:        fig.suptitle(f'Test: {f(test[0])} {dict(less="<",greater=">").get(test[2],"!=")} match {f(test[1])}; Source saccades: {scond}', y=1)
481:                axs[i].scatter(*(rdm0+offset), fc='k', ec='none', s=5, label=('FP 1',None)[(i!=ofix)&(ii>0)])  # match sacc start
[... 1 more lines not kept]
```

**Agent**

I have what I need. Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/xiao-2024.yaml",
 "content": "# Claims for Xiao, Sharma, Kreiman & Livingstone (2024), Nature Neuroscience, \"Feature-selective\n# responses in macaque visual cortex follow eye movements during natural vision\",\n# doi:10.1038/s41593-024-01631-5, on dandiset 000628.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-09,\n# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).\n#\n# Text read. The version of record: the open access JATS text from Europe PMC (PMC11156562; main\n# text, figure legends, Methods, Extended Data figure legends 1 to 9, Data and Code availability).\n# The Supplementary Information file (the Nature Portfolio Reporting Summary) was not provided; no\n# result rests on it. No PDF was provided and no figure page was opened; no number below is read\n# from a figure.\n#\n# Code read. https://github.com/willwx/free_viewing at commit 8b0c4af8e93d2855696dd46644ba107660038ae3\n# (2025-03-12). It holds per-session analysis notebooks (Analysis/script_*.ipynb, run with\n# papermill), postprocessing of per-neuron latency and RF estimates (Postprocessing/), shared\n# routines (lib/, notably self_consistency.py, stats_utils.py, summary_utils.py), precomputed\n# tables (db/: per-unit latency and RF, unit lists, array regions, eye-tracker lags, face ROIs per\n# image) and one summary notebook per figure panel (Summary/). Its test_data folder holds dataset\n# files; they were not opened.\n#\n# Data the paper used, as it reports them. 13 macaques (11 Macaca mulatta, 2 M. nemestrina), 679\n# sessions, 883 h of recording, 4.6 million fixations on thousands of natural images. Chronic arrays\n# (32- or 128-channel floating arrays, 64-channel microwire bundles), Plexon OmniPlex at 40 kHz,\n# threshold-crossing multi-units and online-sorted units (\"neurons\", counted as sums over\n# sessions). Areas V1 (2 monkeys), V2 (1), V4 (3), PIT (1), CIT (8) and AIT (7). Free viewing of\n# images typically 16 x 16 dva for typically 1.5 s, in a pseudorandom block design, interrupted\n# when gaze left the image; a fixation dot before some presentations. Eye tracking at 1 kHz (ISCAN\n# or EyeLink), fixations and saccades detected with ClusterFix. Face-patch arrays in three monkeys\n# (M1 CIT; M2 and M3 AIT; the code names them Pa arrays 1 and 2, Bo array 3, Re array 6).\n# Measured variables are spike times per unit, eye position and fixations, image identity, size,\n# position and timing per presentation. The images and TTL events for one analysis are on OSF\n# (https://osf.io/sde8m/), which the paper and the code name; the face ROIs are in the code's\n# db/ROIs; the DNN is the public timm model vit_large_patch16_384. The archive title is\n# \"Extracellular recording along macaque ventral visual pathway during natural image free viewing\",\n# and its description gives the same 679 sessions, 883 h, 13 monkeys and 4.6 million fixations.\n#\n# Methods shared by the claims (each criterion says which it uses).\n#   F. Fixations. ClusterFix fixations with default parameters (Methods, Fixation detection); a\n#      fixation is kept if it lasts at least 100 ms and lands in the image. Eye times are shifted by\n#      the measured tracker lag of the rig (Methods, Eye tracking; 46, 37, 24 or 5 ms; the code's\n#      db/rig_eye_latency.csv and db/sess_rig_info.csv give the rig per session). The code\n#      (script_0c) also drops fixations within 500 ms of the recording's ends. Zeroth fixation is\n#      the period from image onset to the first eye movement, clipped to image onset (script_0a).\n#   U. Units. Units with no spikes in the second half of a session, or with mean rates differing by\n#      more than 50% between halves, are removed (Methods, Neuron selection). The Methods compare\n#      first and second half; the code (script_0a) compares the second-half rate with the whole\n#      session rate. The Methods reading is the main one, the code's a variant.\n#   L. Per-neuron response latency, which sets the start of the fixed response windows (Methods,\n#      Per-neuron parameter estimates). It is the crossing point of the decorrelated previous- and\n#      current-return self-consistency time courses, estimated hierarchically (array, bank,\n#      electrode, unit), with 200 bootstraps, kept when the bootstrap s.d. is below 25 ms and no\n#      other crossing is within 100 ms, otherwise imputed from the electrode, then the array in the\n#      session, then the array across sessions, then a default per region (40, 40, 50, 65, 80 and\n#      100 ms for V1, V2, V4, PIT, CIT, AIT), lower-bounded at 40 ms. Readings: (a) re-estimated as\n#      the Methods say; (b) the code's precomputed table db/per_unit_latency-fix_on.csv.gz (an\n#      outside input from the paper's own analysis); (c) the region defaults alone, as a check.\n#   S. Return-fixation self-consistency (Results, General feature-selective responses; Methods,\n#      Return-fixation self-consistency; lib/self_consistency.py). Pairs of selected fixations on\n#      the same image within 1 dva, within or across presentations; per neuron, Pearson r between\n#      the two fixations' single-fixation rates across pairs. The code uses at most 10,000 pairs\n#      (random subset), randomises the order within each pair, and tests r > 0 one-tailed by\n#      permuting the partner of each pair (10,000 permutations). Decorrelated pairs exclude pairs\n#      whose nonpaired (preceding or following) fixations, within 100 ms of the saccade, are within\n#      4 dva (Results; script_2a min_sep 4, min_sep_win 100).\n#   V. Visually selective neurons. Return-fixation self-consistency r >= 0.1 and P < 0.01 in the\n#      200-ms window after the neuron's latency (Methods, Neuron selection and Return-fixation\n#      self-consistency). The code (Summary/Fig 3bc) applies the two-stage Benjamini-Krieger-\n#      Yekutieli FDR at q = 0.01 to the P values of all units pooled, and lists the result in\n#      db/unit_sel/visually_selective.csv.gz.\n#   C. Centre estimates and population tests (Methods, Center estimates and statistical tests;\n#      lib/stats_utils.py, lib/summary_utils.py). Means or medians first over neurons per monkey,\n#      then over monkeys; spread by bootstrapping monkeys, then neurons per monkey, 1,000 times.\n#      Population tests permute (sign-flip) per-neuron differences, average over neurons per monkey\n#      and then over monkeys, 10,000 permutations, FDR (two-stage BKY) at 0.01 per analysis.\n#      Neuron-level tests are per neuron per session, FDR-corrected. Per plot, monkeys with fewer\n#      than 5% of the median neuron count across monkeys in a region are excluded, and only neurons\n#      with valid values in all bins and conditions are kept. Monkeys are identified by the session\n#      name's two-letter prefix (code); regions by db/bank_array_regions.csv or the dataset's\n#      electrode metadata.\n#   T. Self-consistency time courses. The Methods say 50-ms bins in 25-ms steps; the code\n#      (script_2a) uses a 50-ms moving-average spike density sampled every 10 ms from -375 to 375 ms\n#      around fixation onset. The Methods reading is the main one; the code's is a variant.\nschema_version: 2\ndataset:\n  archive: dandi\n  id: \"000628\"\npaper: doi:10.1038/s41593-024-01631-5\nclaims:\n- id: dataset-scale\n  statement: The study comprises 679 sessions, 883 h of recording from 13 monkeys and 4.6 million\n    fixations on thousands of natural images.\n  source: Introduction, last paragraph\n  quote: The results summarize 679 experimental sessions, containing 883 h of recording from 13\n    monkeys making 4.6 million fixations on thousands of natural images.\n  expected:\n  - quantity: sessions\n    value: 679\n    tolerance: 67.9\n  - quantity: hours of recording\n    value: 883\n    tolerance: 88.3\n    unit: h\n  - quantity: monkeys\n    value: 13\n    tolerance: 1.3\n  - quantity: fixations\n    value: 4600000\n    tolerance: 460000\n  criterion: Count sessions and distinct subjects; sum session recording durations; count the\n    fixations the dataset holds. The paper does not say whether the fixation count is before or\n    after the selection in F; both counts are reported, and either within tolerance holds.\n- id: areas-per-monkey\n  statement: Recordings covered V1, V2, V4, PIT, CIT and AIT, most in CIT and AIT (eight and seven\n    monkeys), then V4 (three), V1 (two), V2 and PIT (one each).\n  source: Results, paragraph 2\n  quote: Most data were collected in CIT and AIT (eight and seven monkeys ... followed by V4 (three\n    monkeys), V1 (two), V2 and PIT (one each).\n  expected:\n  - quantity: monkeys with CIT recordings\n    value: 8\n    tolerance: 0\n  - quantity: monkeys with AIT recordings\n    value: 7\n    tolerance: 0\n  - quantity: monkeys with V4 recordings\n    value: 3\n    tolerance: 0\n  - quantity: monkeys with V1 recordings\n    value: 2\n    tolerance: 0\n  - quantity: monkeys with V2 recordings\n    value: 1\n    tolerance: 0\n  - quantity: monkeys with PIT recordings\n    value: 1\n    tolerance: 0\n  criterion: Per region, the number of distinct subjects with units recorded there, from the\n    dataset's electrode or array location metadata (or the code's db/bank_array_regions.csv as a\n    variant). Counts are small integers, so they must match exactly.\n- id: presentation-design\n  statement: Image presentations typically lasted up to 1.5 s (410 of 679 sessions) and images were\n    typically 16 x 16 dva (487 of 679 sessions).\n  source: Results, paragraph 1\n  quote: Each image presentation lasted up to 1.5 s typically (in 410 of 679 sessions; range 0.3–60\n    s in other sessions) ... The images were typically shown at a size of 16 × 16 degrees of visual\n    angle (dva; 487 of 679 sessions; range 8 × 8 to 26 × 26 dva in other sessions).\n  expected:\n  - quantity: sessions with 1.5-s presentations\n    value: 410\n    tolerance: 41\n  - quantity: sessions with 16 x 16 dva images\n    value: 487\n    tolerance: 48.7\n  criterion: Per session, the nominal presentation duration and image size from the task\n    parameters the dataset holds. The code (Summary/Fig 1g) takes a session's duration as the mode\n    of its presentation durations (\"mode_dur\"); that reading is used, and the maximum duration is a\n    variant.\n- id: fig1cde-eye-movements\n  statement: An average fixation lasted 276 ms, an average saccade 50 ms, and saccades subtended 5.4\n    dva (mean and s.d. across monkeys 276 +/- 49 ms, 50 +/- 5 ms, 5.4 +/- 0.9 dva).\n  source: Results, paragraph 1; Figure 1c to 1e\n  quote: An average fixation lasted 276 ± 49 ms; an average saccade took 50 ± 5 ms and subtended 5.4\n    ± 0.9 dva (all mean ± s.d. across subjects; Fig. 1c – e ).\n  expected:\n  - quantity: mean fixation duration across monkeys\n    value: 276\n    tolerance: 49\n    unit: ms\n  - quantity: mean saccade duration across monkeys\n    value: 50\n    tolerance: 5\n    unit: ms\n  - quantity: mean saccade size across monkeys\n    value: 5.4\n    tolerance: 0.9\n    unit: dva\n  - quantity: s.d. across monkeys of fixation duration\n    value: 49\n    tolerance: 4.9\n    unit: ms\n  criterion: As in the code (Summary/Fig 1cde), all ClusterFix fixations in presentations, with\n    tracker lag corrected (F), excluding the first fixation of each presentation (clipped to\n    onset); saccades are pairs of consecutive fixations in a presentation, duration the gap\n    between them and size the distance between their positions. Per monkey the mean over all\n    fixations or saccades, then the mean and s.d. over the 13 monkeys. The tolerances are the\n    paper's stated s.d. across subjects. The code applies no 100-ms minimum here; applying it is a\n    variant.\n- id: fig1g-fr-follows-presentation\n  statement: In every area, mean firing rates rose after image onset, stayed elevated while the\n    monkey explored the image and returned to baseline after image offset.\n  source: Results, paragraph 2; Figure 1g\n  quote: mean firing rates (FRs) increased following image onset, remained elevated as the monkey\n    explored the image and returned to baseline after image offset.\n  criterion: All units passing U (not only visually selective ones; Methods, Neuron selection),\n    sessions whose modal presentation lasts 1.5 s, image-onset-aligned rates normalised per unit\n    by its 95th percentile over time (Summary/Fig 1g), averaged per monkey then over monkeys (C).\n    Reproduced when, in every area, the mean over 0.1 to 1.5 s after onset exceeds the mean over\n    the 0.2 s before onset with the bootstrap 95% CIs not overlapping, and the mean over 0.3 to 0.5\n    s after offset is closer to the pre-onset mean than to the presentation mean. The windows are\n    chosen here; the paper fixes none.\n- id: fig2b-face-neurons\n  statement: Of 6,312 neurons recorded from face-patch arrays, 2,683 (42.5%) had a zeroth-fixation\n    face selectivity index of at least 0.2.\n  source: Results, Face-neuron responses were gaze-specific, paragraph 1; Figure 2b\n  quote: Across sessions, we recorded 6,312 neurons from face-patch arrays. Of these neurons, 2,683\n    (42.5%) passed the FSI threshold.\n  data: with_inputs\n  depends_on:\n  - fig3b-visually-selective\n  expected:\n  - quantity: neurons from face-patch arrays\n    value: 6312\n    tolerance: 631\n  - quantity: face neurons (zeroth-fixation FSI >= 0.2)\n    value: 2683\n    tolerance: 268\n  - quantity: fraction of face neurons\n    value: 42.5\n    tolerance: 4.25\n    unit: '%'\n  criterion: Neurons are the visually selective ones (V) on the face-patch arrays (Pa 1 and 2, Bo\n    3, Re 6, per Summary/Fig 2b) with valid FSI in both fixation types; the code shows the 6,312\n    are this set, not all face-patch units. FSI = (a - b)/(a + b) of mean rates in the 150-ms\n    window after the neuron's latency (L) for face and nonface zeroth fixations (Methods,\n    Face-specific analysis). Face fixations are those placing the RF on a face ROI (the code's\n    db/ROIs, an outside input), excluding face fixations followed by a face fixation; nonface\n    fixations put the RF on no ROI and are on images from folders with face ROIs. The RF centre and\n    size per neuron come from the code's db/per_unit_rf.csv.gz (re-estimating them needs the\n    images and the model of fig6b). Classification, open between the Methods (\"within 1 s.d. of\n    the neuronal RF center\") and the code (the RF centre falls in the ROI dilated by half the RF\n    size column r), is run both ways.\n- id: fig2b-fsi-correlated\n  statement: Face selectivity was correlated between zeroth (passive-like) and nonzeroth (active)\n    fixations across neurons in face-patch arrays (r = 0.63, n = 6,312).\n  source: Results, Face-neuron responses were gaze-specific, paragraph 2; Figure 2b\n  quote: Neurons had correlated FSI in the two conditions ( Fig. 2b ; r = 0.63, n = 6,312,\n    one-tailed P < 10 −4 ;\n  data: with_inputs\n  depends_on:\n  - fig2b-face-neurons\n  statistics:\n  - test: permutation test of Pearson correlation, one-tailed, 10,000 permutations\n    statistic: r = 0.63\n    p: 0.0001\n    p_relation: \"<\"\n    n: 6,312 neurons\n  expected:\n  - quantity: Pearson r of zeroth- and nonzeroth-fixation FSI\n    value: 0.63\n    tolerance: 0.063\n  criterion: FSI per neuron for zeroth and for nonzeroth fixations as in fig2b-face-neurons;\n    Pearson r across the neurons and a one-tailed permutation P (shuffling one variable, 10,000\n    permutations, as lib/stats_utils.corr_perm_test). Reproduced when r is within tolerance and P <\n    1e-4.\n- id: fig2b-few-fsi-differ\n  statement: Few neurons had significantly different FSI between zeroth and nonzeroth fixations,\n    39 of 2,683 (1.5%) face neurons and 108 of 6,312 (1.7%) neurons in face-patch arrays.\n  source: Results, Face-neuron responses were gaze-specific, paragraph 2; Figure 2b legend\n  quote: Few neurons had significantly different FSI between zeroth and nonzeroth fixations ( Fig. 2b\n    ; 39 of 2,683 (1.5%) face neurons and 108 of 6,312 (1.7%) neurons in face-patch arrays\n  data: with_inputs\n  depends_on:\n  - fig2b-face-neurons\n  statistics:\n  - test: two-tailed permutation test per neuron, FDR-corrected\n    p: 0.01\n    p_relation: \"<\"\n    corrected: FDR (two-stage Benjamini-Krieger-Yekutieli)\n    n: 6,312 neurons\n  expected:\n  - quantity: face neurons with different FSI\n    value: 39\n    tolerance: 3.9\n  - quantity: fraction of face neurons with different FSI\n    value: 1.5\n    tolerance: 0.15\n    unit: '%'\n  - quantity: face-patch neurons with different FSI\n    value: 108\n    tolerance: 10.8\n  - quantity: fraction of face-patch neurons with different FSI\n    value: 1.7\n    tolerance: 0.17\n    unit: '%'\n  criterion: Per neuron, the difference of nonzeroth minus zeroth FSI against a null made by\n    shuffling fixations between the zeroth and nonzeroth sets within face and within nonface\n    responses (script_1a fsi_perm_test, 10,000 permutations, two-sided), FDR at 0.01 over the\n    6,312 neurons (Summary/Fig 2b). The counts must be within tolerance; the finding (few\n    differ) holds when both fractions are below 5%.\n- id: fig2e-face-responses-follow-fixation\n  statement: Face-neuron responses followed the fixation category across saccades; responses after\n    nonface-to-face saccades exceeded those after nonface-to-nonface saccades, with differences\n    significant before fixation onset.\n  source: Results, Face-neuron responses were gaze-specific, paragraph 3; Figure 2e\n  quote: Responses following nonface-to-face saccades were higher than nonface-to-nonface\n    responses, and the differences became statistically significant before fixation onsets ( Fig.\n    2e ).\n  data: with_inputs\n  depends_on:\n  - fig2b-face-neurons\n  statistics:\n  - test: one-tailed permutation test, population level, per time bin\n    p: 0.01\n    p_relation: \"<\"\n    corrected: FDR\n  criterion: Face neurons from fig2b-face-neurons; saccades between selected fixations, not\n    starting from a zeroth fixation, classed by start and end fixation category (script_1a); rates\n    as a 50-ms moving-average spike density sampled every 10 ms from -375 to 375 ms around\n    fixation onset, normalised per neuron by its minimum and maximum over time across the four\n    categories (Methods, Face-specific analysis). Per monkey (M1 to M3), the population\n    permutation test of C on nonface-to-face minus nonface-to-nonface, one-tailed, FDR 0.01 over\n    time bins (Summary/Fig 2ce). Reproduced when, in every monkey, responses are higher after\n    fixation onset and at least one significant bin lies before 0 ms; partially reproduced when\n    this holds in one or two monkeys.\n- id: fig2e-face-adaptation\n  statement: After face-to-face saccades, face-neuron responses were lower than after\n    nonface-to-face saccades, consistent with adaptation.\n  source: Results, Face-neuron responses were gaze-specific, paragraph 3; Figure 2e\n  quote: in face-to-face saccades, responses were lower than responses following nonface-to-face\n    saccades, consistent with response adaptation.\n  data: with_inputs\n  depends_on:\n  - fig2e-face-responses-follow-fixation\n  criterion: Same neurons, saccades and normalised responses as fig2e-face-responses-follow-fixation.\n    The paper reports no test for this; the code (script_1a stat_tests_sacc) runs a two-sided\n    comparison of nonface-to-face with face-to-face, so the population test of C, two-sided, FDR\n    0.01 over bins, is used. Reproduced when in every monkey the median normalised response from 0\n    to 200 ms after fixation onset is lower for face-to-face, with at least one significant bin in\n    that window (the window is chosen here).\n- id: ed1-large-saccades\n  statement: Significant prefixation differences between nonface-to-face and nonface-to-nonface\n    responses persisted for saccades of at least 4 dva.\n  source: Results, Face-neuron responses were gaze-specific, paragraph 3; Extended Data Fig. 1\n  quote: Significant prefixation differences persisted for large (≥4 dva) saccades ( Extended Data\n    Fig. 1 ),\n  data: with_inputs\n  depends_on:\n  - fig2e-face-responses-follow-fixation\n  criterion: As fig2e-face-responses-follow-fixation, restricted to saccades of at least 4 dva\n    whose surrounding fixations within 100 ms of the saccade are also at least 4 dva apart\n    (script_0c, large saccade subset). Reproduced when at least one significant bin lies before 0\n    ms in every monkey; partially reproduced in one or two.\n- id: fig3b-visually-selective\n  statement: Of 66,260 neurons, 26,975 (40.7%) had return-fixation self-consistency of at least 0.1\n    and significantly above zero.\n  source: Results, General feature-selective responses were gaze-specific, paragraph 2; Figure 3b\n  quote: Of all 66,260 neurons across sessions, 26,975 (40.7%) had return-fixation self-consistency\n    r ≥ 0.1 and significantly above zero ( Fig. 3b ).\n  statistics:\n  - test: one-tailed permutation test per neuron, FDR-corrected (selection threshold)\n    p: 0.01\n    p_relation: \"<\"\n  expected:\n  - quantity: neurons\n    value: 66260\n    tolerance: 6626\n  - quantity: visually selective neurons\n    value: 26975\n    tolerance: 2698\n  - quantity: fraction visually selective\n    value: 40.7\n    tolerance: 4.07\n    unit: '%'\n  criterion: Units after U; fixations F; self-consistency S with all return pairs (not\n    decorrelated) in the 200-ms window after the neuron's latency (L, readings a and b); selection\n    V. The denominator is open between all units after U and the units with a valid\n    self-consistency (the code prints the fraction over the latter); both are reported, and the\n    claim holds when the counts match under either.\n- id: fig3c-gaze-specific\n  statement: Of the visually selective neurons, 95.7% had higher self-consistency for return\n    fixations than for any two fixations on the same image, and 60.7% significantly so.\n  source: Results, General feature-selective responses were gaze-specific, paragraph 3; Figure 3c\n  quote: Of the 26,975 feature-selective neurons, 95.7% showed higher self-consistency during return\n    fixations, and 60.7% reached statistical significance.\n  depends_on:\n  - fig3b-visually-selective\n  statistics:\n  - test: one-tailed permutation test per neuron, return against same-image self-consistency\n    p: 0.01\n    p_relation: \"<\"\n    corrected: FDR\n    n: 26,975 neurons\n  expected:\n  - quantity: fraction with return > same-image self-consistency\n    value: 95.7\n    tolerance: 9.57\n    unit: '%'\n  - quantity: fraction significantly higher\n    value: 60.7\n    tolerance: 6.07\n    unit: '%'\n  criterion: Same window and pairs as fig3b-visually-selective; same-image pairs are all pairs of\n    selected fixations on the same image regardless of distance (script_2d, positions set to zero).\n    The test permutes pairs between the two conditions (lib/self_consistency.py,\n    pairwise_self_consistency_perm_test, unpaired, 10,000 permutations), one-tailed, FDR at 0.01\n    over all neurons (Summary/Fig 3bc). Both fractions are over the visually selective neurons.\n- id: fig3e-example-neuron\n  statement: For an example neuron, responses paired by current-return fixations were more\n    self-consistent after fixation onset than before (r = 0.57 against 0.29), and responses paired\n    by previous-return fixations were more self-consistent before onset (0.59) and less after\n    (0.35).\n  source: Results, General feature-selective responses were gaze-specific, paragraphs 4; Figure 3e\n  quote: Responses were more self-consistent after fixation onsets than before ( r = 0.57 versus\n    0.29). ... self-consistency was higher prefixation ( Fig. 3e , third versus first subplot; r =\n    0.59 versus 0.29) and lower postfixation (second versus fourth subplots; r = 0.57 versus 0.35).\n  expected:\n  - quantity: current-return r, 0 to 200 ms\n    value: 0.57\n    tolerance: 0.057\n  - quantity: current-return r, -200 to 0 ms\n    value: 0.29\n    tolerance: 0.029\n  - quantity: previous-return r, -200 to 0 ms\n    value: 0.59\n    tolerance: 0.059\n  - quantity: previous-return r, 0 to 200 ms\n    value: 0.35\n    tolerance: 0.035\n  criterion: The example neuron is session Pa200515, unit 4a (Summary/Fig 3efg). Rates in -200 to 0\n    and 0 to 200 ms around fixation onset; Pearson r across return pairs paired by the current or\n    previous fixation (S). Whether these pairs are decorrelated is open (the notebook loads both\n    the decorrelated and the plain results); both are reported, and either within tolerance holds.\n- id: fig3h-gaze-specific-dynamics\n  statement: In every area, decorrelated self-consistency was higher for current-return than for\n    previous-return pairs after fixation onset, and the reverse before it, showing gaze-specific\n    responses across areas.\n  source: Results, Response self-consistency, paragraph 1; Figure 3h\n  quote: Figure 3h shows the average decorrelated self-consistency time courses for visually\n    selective neurons, separately per visual area. The responses showed gaze specificity across\n    areas.\n  depends_on:\n  - fig3b-visually-selective\n  statistics:\n  - test: one-tailed permutation test, population level, per time bin\n    p: 0.01\n    p_relation: \"<\"\n    corrected: FDR\n  criterion: Visually selective neurons (V), decorrelated current- and previous-return pairs (S),\n    time courses T (both readings), means per monkey then over monkeys per area (C). The population\n    test of C on current minus previous, two-sided in the code's Summary/Fig 3h with the sign\n    giving the direction (the legend says one-tailed in each direction). Reproduced when in every\n    area some bins after fixation onset show current significantly above previous and some bins\n    before onset show previous significantly above current; partially reproduced when the first\n    holds in every area and the second in fewer.\n- id: ed2a-within-between\n  statement: Gaze specificity held for within-presentation and between-presentation return\n    fixations analysed separately.\n  source: Results, Response self-consistency, paragraph 1; Extended Data Fig. 2a\n  quote: This conclusion did not change for within- and between-presentation return fixations\n    analyzed separately ( Extended Data Fig. 2a ).\n  depends_on:\n  - fig3h-gaze-specific-dynamics\n  criterion: As fig3h-gaze-specific-dynamics, separately for return pairs within one presentation\n    and pairs across presentations, pooled over areas as in Extended Data Fig. 2a. Reproduced when\n    both pair types show significant current-above-previous bins after onset; partially reproduced\n    when one does.\n- id: ed2bc-zeroth-vs-nonzeroth\n  statement: Return-fixation and same-image self-consistency were correlated between zeroth and\n    nonzeroth fixations (r = 0.28 and 0.35) and slightly lower for nonzeroth fixations (by 0.03 and\n    0.08).\n  source: Extended Data Fig. 2b and 2c legend\n  quote: The self-consistency was correlated between zeroth and nonzeroth fixations ( r = 0.28.\n    0.35) and slightly lower for non-zeroth fixations (difference = 0.03, 0.08; P < 10 −156 , P ≈\n    0, Wilcoxon signed-rank test, uncorrected)\n  depends_on:\n  - fig3b-visually-selective\n  statistics:\n  - about: return-fixation self-consistency, zeroth against nonzeroth\n    test: Wilcoxon signed-rank test, uncorrected\n    p: 1.0e-156\n    p_relation: \"<\"\n  - about: same-image self-consistency, zeroth against nonzeroth\n    test: Wilcoxon signed-rank test, uncorrected\n    p: 0\n  expected:\n  - quantity: r across neurons, return-fixation self-consistency\n    value: 0.28\n    tolerance: 0.028\n  - quantity: r across neurons, same-image self-consistency\n    value: 0.35\n    tolerance: 0.035\n  - quantity: zeroth minus nonzeroth, return-fixation self-consistency\n    value: 0.03\n    tolerance: 0.003\n  - quantity: zeroth minus nonzeroth, same-image self-consistency\n    value: 0.08\n    tolerance: 0.008\n  criterion: Visually selective neurons; self-consistency as in fig3c-gaze-specific computed once\n    with zeroth fixations only and once with nonzeroth fixations only (script_2d ifix_sel 0 and\n    1). Whether the difference is of means or medians is open; both are reported. Reproduced when\n    the r values and one reading of the differences are within tolerance and both Wilcoxon tests\n    give P below the stated bounds (P below 1e-100 for the second, read as \"P ≈ 0\").\n- id: fig4a-spatial-precision\n  statement: Self-consistency increased for closer return fixations, down to a threshold of 0.25\n    dva, in all areas.\n  source: Results, Precise spatial selectivity and no fixation integration, paragraph 1; Figure 4a\n  quote: The self-consistency increased for closer-by fixations (that is, lower thresholds; Fig. 4a\n    ) down to 0.25 dva across all areas, approaching our eye-tracking resolution.\n  depends_on:\n  - fig3b-visually-selective\n  criterion: Visually selective neurons; self-consistency (S, 200-ms window after latency, as in\n    Fig. 3b) for return thresholds 0.25, 0.5, 1, 2, 4, 8 and 16 dva (Summary/Fig 4a); median over\n    neurons per monkey then over monkeys, with bootstrap m.a.d. (legend). Reproduced when in every\n    area the value at 0.25 dva is the highest and the values fall from 0.25 to 16 dva without a\n    rise larger than the bootstrap m.a.d.; partially reproduced when this holds down to 0.5 or 1\n    dva only.\n- id: fig4c-no-integration\n  statement: Self-consistency for return fixations (within 1 dva), all same-image fixations and\n    distant fixations (more than 8 dva apart) remained different throughout 1.5-s presentations,\n    consistent with retinotopic responses and against an integrating stable representation; all\n    three dropped over the presentation.\n  source: Results, Precise spatial selectivity and no fixation integration, paragraph 2; Figure 4c\n  quote: The self-consistency measures remained different throughout an image presentation,\n    consistent with the null, retinotopic, hypothesis and contradicting the hypothesis of an\n    integrating stable representation.\n  depends_on:\n  - fig3b-visually-selective\n  criterion: Visually selective neurons; sessions with 1.5-s presentations; rates in 200-ms bins\n    with 50-ms steps; two bins paired when any two fixations overlapping them satisfy the rule\n    (return within 1 dva, same image, distant beyond 8 dva) (Methods, Return-fixation\n    self-consistency); means per monkey then over monkeys per area, with bootstrap 95% CI;\n    areas with at least 25 neurons (Summary/Fig 4c). The paper gives no test. \"Remained different\"\n    is read as (a) return above same-image above distant at every bin from 0 to 1.5 s, and (b) the\n    same with non-overlapping 95% CIs at every bin. Reproduced when (a) holds in every area and\n    (b) in most; the drop is reported as the change from the first to the last bin.\n- id: fig5ab-latency\n  statement: Feature-selective response latencies after fixation onset were mostly positive and\n    increased along the hierarchy; the fraction of negative-latency neurons ranged from none in PIT\n    to 11% in AIT and 15% in V1, and their latencies from -4 ms in V1 to -32 ms in V2.\n  source: Results, Limited evidence for predictive remapping, paragraph 1; Figure 5a and 5b\n  quote: The fraction of negative-latency neurons ranged from none in PIT to 11% (6% to 15%) in AIT\n    and 15% (0% to 45%) in V1 (mean and bootstrap 95% confidence interval (95% CI)). The negative\n    latencies ranged from −4 ms (−9 to −1 ms) in V1 to −32 ms (−41 to −23 ms) in V2\n  depends_on:\n  - fig3c-gaze-specific\n  expected:\n  - quantity: fraction negative latency, AIT\n    value: 11\n    ci: [6, 15]\n    unit: '%'\n  - quantity: fraction negative latency, V1\n    value: 15\n    ci: [0, 45]\n    unit: '%'\n  - quantity: fraction negative latency, PIT\n    value: 0\n    tolerance: 0\n    unit: '%'\n  - quantity: mean negative latency, V1\n    value: -4\n    ci: [-9, -1]\n    unit: ms\n  - quantity: mean negative latency, V2\n    value: -32\n    ci: [-41, -23]\n    unit: ms\n  criterion: Neurons are the fixation-selective ones (visually selective and significant in\n    fig3c-gaze-specific; Summary/Fig 5ab). Latency is the crossing point of L, at unit level, not\n    imputed. Which estimates are kept is open between the Methods (bootstrap s.d. below 25 ms, no\n    other crossing within 100 ms) and the code's Fig. 5a,b input (fix_on_latency-more, bootstrap\n    s.d. and bias below 50 ms, at least 25% of bootstraps valid); both are run. Means per monkey\n    then over monkeys, bootstrap 95% CI (C). Reproduced when, under one reading, each value lies in\n    its interval (the PIT fraction is zero), and the mean latency increases from V1 or V2 to AIT.\n- id: fig5c-fixation-faster-than-image\n  statement: In 787 neurons with both estimates, fixation- and image-onset latencies covaried (r =\n    0.27) and fixation-onset latencies were smaller by 19 +/- 29 ms.\n  source: Results, Limited evidence for predictive remapping, paragraph 2; Figure 5c\n  quote: We directly compared the fixation- and image-onset latencies in 787 neurons for which we\n    could estimate both with bootstrap s.d. < 25 ms. The two latencies covaried across neurons (\n    Fig. 5c ; r = 0.27, P < 10 −4 ). Fixation-onset latencies were statistically smaller than\n    image-onset latencies by 19 ± 29 ms (mean ± s.d. across neurons; P < 10 −62 , one-tailed\n    Wilcoxon signed-rank test)\n  depends_on:\n  - fig5ab-latency\n  statistics:\n  - about: correlation of the two latencies\n    test: permutation test of Pearson correlation\n    statistic: r = 0.27\n    p: 0.0001\n    p_relation: \"<\"\n    n: 787 neurons\n  - about: fixation-onset against image-onset latency\n    test: one-tailed Wilcoxon signed-rank test\n    p: 1.0e-62\n    p_relation: \"<\"\n    n: 787 neurons\n  expected:\n  - quantity: neurons with both latencies\n    value: 787\n    tolerance: 78.7\n  - quantity: Pearson r between latencies\n    value: 0.27\n    tolerance: 0.027\n  - quantity: image-onset minus fixation-onset latency, mean\n    value: 19\n    tolerance: 29\n    unit: ms\n  criterion: Fixation-onset latency as in fig5ab-latency with the strict criteria (s.d. below 25\n    ms); image-onset latency from zeroth-fixation return self-consistency, the time it rises above\n    half its peak nearest a central time, with the same hierarchy and bootstraps (Methods,\n    Response latency estimates), image-onset latency clamped above 0 (Postprocessing/Latency);\n    fixation-selective neurons with both kept. The tolerance on the mean is the stated s.d. across\n    neurons. Reproduced when the counts and r are within tolerance, the correlation permutation P\n    < 1e-4, and the one-tailed Wilcoxon P < 1e-62 with fixation-onset latencies smaller.\n- id: fig5f-no-individual-face-prediction\n  statement: Without saccade matching, the fraction of face neurons responding more to\n    nonface-to-face than nonface-to-nonface saccades exceeded chance before fixation onset in all\n    monkeys; with matched saccades it did so only after fixation onset.\n  source: Results, Limited evidence for predictive remapping, paragraph 3; Figure 5f\n  quote: Without matching saccades, this fraction exceeded the chance level before fixation onsets\n    in all monkeys ( Fig. 5f , left), consistent with the population-level statistics ( Fig. 2e ).\n    With matched saccades, more neurons than chance showed statistical differences only after\n    fixation onsets ( Fig. 5f , right).\n  data: with_inputs\n  depends_on:\n  - fig2b-face-neurons\n  statistics:\n  - about: unmatched saccades, per neuron\n    test: one-tailed Mann-Whitney U test, FDR-corrected\n    p: 0.01\n    p_relation: \"<\"\n  - about: matched saccades, per neuron\n    test: one-tailed Wilcoxon test on paired samples, FDR-corrected\n    p: 0.01\n    p_relation: \"<\"\n  criterion: Face neurons and saccade categories as in fig2e-face-responses-follow-fixation.\n    Matching pairs each nonface-to-face saccade with a nonface-to-nonface saccade starting within 1\n    dva and ending at least 4 dva away (Fig. 5d legend; script_1b). Per neuron and 10-ms time\n    point, the one-tailed tests named, with FDR at 0.01 per time point across neurons\n    (Summary/Fig 5ef); the code's paired test is the Wilcoxon signed-rank test. Chance is 0.01 (the\n    notebook's dashed line). \"Exceeded chance\" is read as (a) the fraction above 0.01, and (b) the\n    lower bound of its bootstrap 95% CI above 0.01. Reproduced when, under one reading, every\n    monkey exceeds chance at some time before 0 without matching, and with matching no monkey does\n    before 0 while some do after.\n- id: fig5hi-no-individual-feature-prediction\n  statement: No individual neuron had significantly higher self-consistency before fixation onset\n    for return-fixation pairs than for matched nonreturn pairs.\n  source: Results, Limited evidence for predictive remapping, paragraph 4; Figure 5h and 5i\n  quote: Figure 5h , right, and 5i compare matched saccades and show that no individual neuron had\n    significantly higher self-consistency before fixation onsets than explained by presaccadic\n    inputs.\n  depends_on:\n  - fig3b-visually-selective\n  statistics:\n  - test: one-tailed permutation test per neuron, FDR-corrected\n    p: 0.01\n    p_relation: \"<\"\n  criterion: A claim of absence, judged on the paper's test. Visually selective neurons; for each\n    current-return pair, each saccade matched as in fig5f (start within 1 dva, end at least 4 dva\n    away) and the two match saccades must not form a return pair (Fig. 5g legend;\n    script_2b); per neuron and time bin (T), the one-tailed permutation test of return minus match\n    self-consistency (lib/self_consistency.py, 10,000 permutations), FDR at 0.01. Reproduced when\n    no neuron is significant in any bin ending before fixation onset; not reproduced when any is.\n    The number of significant neurons per bin is reported either way.\n- id: fig6b-models-predict-free-viewing\n  statement: Image-computable models (a pretrained ViT plus a linear mapping) predicted single-fixation\n    free-viewing responses and captured a similar fraction of the explainable response during\n    zeroth and nonzeroth fixations.\n  source: Results, Computational models predicted per-fixation responses, paragraph 2; Figure 6b\n  quote: Models captured a similar fraction of the explainable (that is, self-consistent) responses\n    during passive-viewing-like zeroth fixations and free viewing (nonzeroth fixations).\n  data: with_inputs\n  depends_on:\n  - fig3b-visually-selective\n  criterion: Images from OSF (sde8m); timm vit_large_patch16_384, layer blocks.13.attn.qkv, features\n    averaged over tokens (3,072 dimensions); 4 x 4 dva fixation-centred patches on a 1-dva grid,\n    padded with gray; Ridge regression alpha 1e5; fivefold cross-validation across images; Pearson\n    r on held-out fixations; normalised fit = (r divided by return self-consistency, values <= 0\n    excluded, clipped to 0 to 1) squared (Methods, Computational model). Responses in the 200-ms\n    window after latency (L). Means per monkey then over monkeys, bootstrap 95% CI. The paper gives\n    no test of \"similar\"; readings are (a) the CIs of zeroth and nonzeroth fits overlap in every\n    area, (b) in most areas. Reproduced when the fits are above zero in every area and (a) holds;\n    partially reproduced under (b) alone.\n- id: fig6d-example-rf\n  statement: The model-mapped RF of an example CIT neuron contained a focal region of high model fit\n    about 3 dva across, and free-viewing RFs agreed with conventionally mapped RFs.\n  source: Results, Models revealed retinotopic RFs, paragraph 2; Figure 6d; Extended Data Fig. 7\n  quote: The RF contains a focal region of high model fit about 3 dva across. RFs inferred from\n    free-viewing data were consistent with conventionally mapped RFs in this and other arrays (\n    Extended Data Fig. 7 ; example neuron from Pa array 1).\n  data: with_inputs\n  depends_on:\n  - fig6b-models-predict-free-viewing\n  expected:\n  - quantity: example RF extent\n    value: 3\n    tolerance: 0.3\n    unit: dva\n  criterion: Model-based RF mapping as in the Methods (15 x 15 grid of 2 x 2 dva patches at -7 to 7\n    dva, one model per offset, then the peak-location weights projected to a scalar map correlated\n    with responses; maps clipped at 0 and squared, Gaussian fit). The example neuron is the one in\n    Fig. 6d from Pa array 1 (Summary/Fig 6de names it). Extent is read as the Gaussian FWHM\n    (2.355 x sqrt(ab), Extended Data Fig. 8 legend). Agreement with conventional mapping needs the\n    flashed-stimulus mapping sessions; it holds when, for the arrays with both, the median model\n    RF centre lies within the m.a.d. of the conventional centre.\n- id: fig6f-rf-follows-saccade\n  statement: Across areas, RF 1 was more evident before the saccade and RF 2 after it, and RF 2\n    evidence exceeded the midpoint control only after saccade onset.\n  source: Results, Models revealed retinotopic RFs, paragraphs 4 and 5; Figure 6f\n  quote: RF 2 evidence exceeded the midpoint control only after saccade onsets at the population\n    level ( Fig. 6f , top horizontal purple bars)\n  data: with_inputs\n  depends_on:\n  - fig6d-example-rf\n  statistics:\n  - test: one-tailed permutation test, population level, per time bin\n    p: 0.01\n    p_relation: \"<\"\n    corrected: FDR\n  criterion: RF maps anchored to the pre-saccadic fixation, the post-saccadic fixation and their\n    midpoint, responses aligned to saccade onset in 50-ms bins from -375 to 375 ms in 25-ms steps,\n    each bin modelled separately; RF presence is the Gaussian goodness-of-fit across the 5 x 4\n    directed pairs of CV splits (Methods). Population test of C, RF 2 minus midpoint, one-tailed\n    (Summary/Fig 6f). \"After saccade onset\" is read as bins whose centre, or as bins whose start,\n    is at or after 0 ms. Reproduced when, in every area, under one reading, all significant RF 2\n    bins are after onset, and RF 1 exceeds RF 2 before onset and RF 2 exceeds RF 1 after it.\n- id: fig7d-no-expansion-limited-prediction\n  statement: The midpoint RF evidence peaked with RF 1 and RF 2, unlike perisaccadic expansion; V4\n    showed significantly higher predictive RF 2 evidence than match saccades from -50 to 0 ms\n    relative to saccade onset; no similar evidence was found for history integration.\n  source: Results, Modeling showed no perisaccadic RF prediction or expansion, paragraphs 2 and 3;\n    Figure 7d\n  quote: Population-level statistical tests identified a time window (−50 to 0 ms to saccade onsets)\n    in which V4 neurons had significantly higher predictive RF 2 evidence than for match saccades,\n    even after adjusting for overall lower model fits due to imperfect matching ( Fig. 7d ).\n  data: with_inputs\n  depends_on:\n  - fig6f-rf-follows-saccade\n  statistics:\n  - test: one-tailed permutation test, population level, per time bin\n    p: 0.01\n    p_relation: \"<\"\n    corrected: FDR\n  criterion: Saccade-normalised maps at relative positions -0.5 to 1.5 in steps of 0.25 (Methods);\n    match saccades as in fig5f; the match RF 2 course adjusted by the linear fit of the match RF 1\n    course to the original over all neurons (Methods, Adjusting model fit). Population test of C,\n    RF 2 original minus adjusted match, one-tailed (Summary/Fig 7cd). Reproduced when V4 has\n    significant bins within -50 to 0 ms; the midpoint peak time and the RF 1 and RF 2 peak times\n    are reported per area (the expansion part holds when the midpoint peaks within one bin of\n    either). For history integration the paper names no test; the same test on RF 1 original\n    minus adjusted match after saccade onset is reported as a check, and the claim's history part\n    holds when it finds no significant bin after 50 ms.\n- id: ed9b-well-fit-prediction\n  statement: Among well-fit neurons (normalised fit at least 0.5), V4 still showed predictive RF 2\n    activity, and V2 and AIT additionally showed significant differences from -25 to 25 ms relative\n    to saccade onset.\n  source: Results, Modeling showed no perisaccadic RF prediction or expansion, paragraph 3; Extended\n    Data Fig. 9b\n  quote: Considering only well-fit neurons, the V4 population still showed predictive RF 2 activity,\n    while the V2 and AIT populations additionally showed statistically significant differences −25\n    to 25 ms relative to saccade onset ( Extended Data Fig. 9b ).\n  data: with_inputs\n  depends_on:\n  - fig7d-no-expansion-limited-prediction\n  criterion: As fig7d-no-expansion-limited-prediction, restricted to neurons with normalised model\n    fit of at least 0.5 in fig6b. Reproduced when V4 has a significant bin before 0 ms and V2 and\n    AIT each have a significant bin centred at 0 ms (the -25 to 25 ms bin); partially reproduced\n    when two of the three hold.\n"
}
```

```
File created successfully at: claims/xiao-2024.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  sed -n '/"expected": {/,$p' schemas/claims.schema.json | sed -n '/"\$defs"\|"definitions"/,$p' | head -5; python - <<'EOF'
import json;s=json.load(open('schemas/claims.schema.json'))
d=s.get('$defs') or s.get('definitions')
print(json.dumps(d.get('expected'),indent=0)[:1500])
print(json.dumps(s['properties']['claims']['items']['properties']['statistics'],indent=0)[:1500])
EOF
python tools/claims_check.py claims/xiao-2024.yaml paper/10.1038-s41593-024-01631-5.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import json;s=json.load(open('schemas/claims.schema.json'))
print(json.dumps(s['properties']['claims']['items']['properties']['expected'],indent=0)[:1500])
print(json.dumps(s['$defs']['statistic'],indent=0)[:2500])
EOF
grep -rn -B3 -A3 "ci:" claims/*.yaml | grep -A6 "expected\|tolerance" | head -30
```

```
{
"description": "The reported numbers the claim rests on, each with a tolerance: one, or a list.",
"oneOf": [
{
"$ref": "#/$defs/expected"
},
{
"type": "array",
"minItems": 1,
"items": {
"$ref": "#/$defs/expected"
}
}
]
}
{
"type": "object",
"additionalProperties": false,
"anyOf": [
{
[... 102 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/xiao-2024.yaml",
 "old_string": "  depends_on:\n  - fig3c-gaze-specific\n  expected:\n  - quantity: fraction negative latency, AIT\n    value: 11\n    ci: [6, 15]\n    unit: '%'\n  - quantity: fraction negative latency, V1\n    value: 15\n    ci: [0, 45]\n    unit: '%'\n  - quantity: fraction negative latency, PIT\n    value: 0\n    tolerance: 0\n    unit: '%'\n  - quantity: mean negative latency, V1\n    value: -4\n    ci: [-9, -1]\n    unit: ms\n  - quantity: mean negative latency, V2\n    value: -32\n    ci: [-41, -23]\n    unit: ms",
 "new_string": "  depends_on:\n  - fig3c-gaze-specific\n  statistics:\n  - about: fraction of negative-latency neurons, AIT\n    ci:\n      level: 0.95\n      low: 6\n      high: 15\n      unit: '%'\n  - about: fraction of negative-latency neurons, V1\n    ci:\n      level: 0.95\n      low: 0\n      high: 45\n      unit: '%'\n  - about: mean negative latency, V1\n    ci:\n      level: 0.95\n      low: -9\n      high: -1\n      unit: ms\n  - about: mean negative latency, V2\n    ci:\n      level: 0.95\n      low: -41\n      high: -23\n      unit: ms\n  expected:\n  - quantity: fraction negative latency, AIT\n    value: 11\n    tolerance: 5\n    unit: '%'\n  - quantity: fraction negative latency, V1\n    value: 15\n    tolerance: 30\n    unit: '%'\n  - quantity: fraction negative latency, PIT\n    value: 0\n    tolerance: 0\n    unit: '%'\n  - quantity: mean negative latency, V1\n    value: -4\n    tolerance: 5\n    unit: ms\n  - quantity: mean negative latency, V2\n    value: -32\n    tolerance: 9\n    unit: ms"
}
```

```
The file claims/xiao-2024.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/xiao-2024.yaml",
 "old_string": "then over monkeys, bootstrap 95% CI (C). Reproduced when, under one reading, each value lies in\n    its interval (the PIT fraction is zero), and the mean latency increases from V1 or V2 to AIT.",
 "new_string": "then over monkeys, bootstrap 95% CI (C). The tolerances are the larger distance from each value\n    to a bound of the paper's 95% CI; the value must also lie inside that CI. Reproduced when,\n    under one reading, each value lies in its interval (the PIT fraction is zero), and the mean\n    latency increases from V1 or V2 to AIT."
}
```

```
The file claims/xiao-2024.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/xiao-2024.yaml",
 "old_string": "paragraphs 4; Figure 3e",
 "new_string": "paragraph 3; Figure 3e"
}
```

```
The file claims/xiao-2024.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  sed -i 's/paragraph 3; Figure 3e/paragraph 4; Figure 3e/; s/source: Results, Response self-consistency, paragraph 1; Figure 3h/source: Results, General feature-selective responses were gaze-specific, last paragraph (after the Figure 5 legend); Figure 3h/; s/source: Results, Response self-consistency, paragraph 1; Extended Data Fig. 2a/source: Results, General feature-selective responses were gaze-specific, last paragraph; Extended Data Fig. 2a/' claims/xiao-2024.yaml; grep -n "—\|rather" claims/xiao-2024.yaml; python - <<'EOF'
import yaml,re
d=yaml.safe_load(open('claims/xiao-2024.yaml'))
for c in d['claims']:
    for k,v in c.items():
        if isinstance(v,str) and ': ' in v: print(c['id'],k)
EOF
python tools/claims_check.py claims/xiao-2024.yaml paper/10.1038-s41593-024-01631-5.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python -c "
import yaml;d=yaml.safe_load(open('claims/xiao-2024.yaml'))['claims']
print(len(d), sum('statistics' in c for c in d), sum(len(c.get('statistics',[])) for c in d), sum('criterion' in c for c in d), sum('expected' in c for c in d), {c.get('data','dataset') for c in d}, sum(c.get('data')=='with_inputs' for c in d))"; git status --short
```

```
28 13 19 28 14 {'dataset', 'with_inputs'} 12
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? claims/xiao-2024.yaml
?? scripts
```

**Agent**

I wrote `claims/xiao-2024.yaml`, and the quote checker passes it: 28 claims, 28 quotes, 0 problems. Nothing was committed.

**Text read.** I used the version of record from Europe PMC (PMC11156562, open access). It has the main text, figure legends, Methods and the legends of Extended Data Figs. 1 to 9. The Supplementary Information file, which is only the Reporting Summary, was not provided, but no result depends on it. There was no PDF, so no figure page was opened and no number comes from a figure. I also read the paper's code at github.com/willwx/free_viewing, commit 8b0c4af. Its `test_data` folder holds dataset files, which I did not open.

**Counts.**
- **Quotes:** all 28 claims have one; none needed an `inferred` note.
- **Statistics:** 13 claims carry 19 entries (tests and 95% CIs).
- **Expected values:** 14 claims have them.
- **Criteria:** all 28 claims have one.
- **Data:** 16 claims use the dataset alone. 12 are `with_inputs`, because they need things the dataset does not hold: the images on OSF (sde8m), the face regions in the code's `db/ROIs`, the public ViT model, or the per-neuron receptive-field table in the code.

**Details the paper leaves open, and the readings named.**
- **Neuron latency** (it sets the start of each neuron's response window): (a) re-estimate it as the Methods describe; (b) use the code's precomputed table, `db/per_unit_latency-fix_on.csv.gz`; (c) the per-region default latencies alone, as a check.
- **Unit stability exclusion:** the Methods compare the first and second halves of a session; the code compares the second half with the whole session. The Methods reading is the main one, the code's a variant.
- **Self-consistency time bins:** the Methods say 50-ms bins in 25-ms steps; the code uses a 50-ms moving average sampled every 10 ms. Both are run.
- **Fig. 3b denominator:** either all units, or only units with a valid self-consistency value (the code reports the latter).
- **Face versus nonface fixation:** the Methods say "within 1 s.d. of the RF center"; the code checks whether the RF centre falls in the face region enlarged by half the RF size. Both are run.
- **Which latency estimates Fig. 5a,b keep:** the Methods' strict cut (bootstrap s.d. below 25 ms) or the code's looser set (below 50 ms).
- **Fig. 5f "exceeded chance":** either the fraction is above 0.01, or the lower bound of its 95% CI is.
- **Fig. 3e example neuron:** whether its return pairs are decorrelated is open; both are reported.
- **Ext. Data Fig. 2 differences:** whether they are of means or medians; both are reported.
- **Unique to the code:** the code settles the Fig. 1g normalisation and names the example neurons (Pa200515 unit 4a for Fig. 3e).

**Untested wording, where I chose the test.** The paper gives no test for these, so each criterion names readings or sets a rule, and says so:
- "similar" in Fig. 6b, read through overlapping 95% CIs;
- "remained different" in Fig. 4c;
- the face-to-face adaptation result;
- the absence of history integration in Fig. 7d;
- the windows used for Fig. 1g.

**Tolerances.** Where the paper states a spread I used it, as the protocol says, for example the s.d. across monkeys in the eye-movement numbers. Two cases are loose because of that:
- The 19 ± 29 ms latency gap takes the s.d. across neurons as its tolerance, so a recomputed mean anywhere from about -10 to 48 ms would pass. That claim also requires the one-tailed Wilcoxon test to agree, which keeps the direction.
- The Fig. 5b values use the larger distance from each value to a bound of the paper's 95% CI, and must also lie inside that CI.

**What a claim needed that the paper lacks.** There are two gaps:
- **Conventional RF mapping data:** the agreement claim in Ext. Data Fig. 7 needs the flashed-stimulus mapping sessions. The paper does not say where these are; the author must find out whether the dataset holds them.
- **Re-estimating RFs:** this requires the OSF images and the ViT model, so the face claims rely on the code's RF table unless the author redoes the modelling.

## End of run

40 turns, 6 minutes, $2.99 at API prices, result: success.
