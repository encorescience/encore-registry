# panzeri-2025 · claims · run 49062326386

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper/ | grep -i panzeri; ls claims | head; wc -l claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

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

**Agent calls Bash**

```bash
ls paper/ | head; ls paper | wc -l; ls -R paper | grep -i -n panzeri
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; wc -c paper/*.txt; head -30 paper/*.txt; cat papers/datasets/panzeri-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

The text is ~120 KB; I'll read it all.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2025.11.24.690099.txt",
 "offset": 30,
 "limit": 150
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2025.11.24.690099.txt",
 "offset": 180,
 "limit": 200
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The text drops the equations and the R model formula. Let me look at the supplement PDF.

**Agent calls Bash**

```bash
cd paper; python -c "
import pypdf,sys
r=pypdf.PdfReader('10.1101-2025.11.24.690099.supp-media-1.pdf'); print(len(r.pages))
for i,p in enumerate(r.pages): print('=== page',i+1); print(p.extract_text())
" 2>&1 | head -400
```

```
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import pypdf,sys
ModuleNotFoundError: No module named 'pypdf'
```

**Agent calls Bash**

```bash
cd  which pdftotext pdfinfo; python -c "import fitz" 2>&1; pdfinfo paper/*.pdf 2>&1 | head
```

Result: not kept, because it reads the paper's text.

**Agent**

Reading the PDF directly.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2025.11.24.690099.supp-media-1.pdf",
 "pages": "1-10"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls -la paper/; pip download 2>/dev/null | head -1; pip install --quiet pypdf 2>&1 | tail -2; python -c "import pypdf; print('ok')"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python -c "
import pypdf
r=pypdf.PdfReader('paper/10.1101-2025.11.24.690099.supp-media-1.pdf'); print(len(r.pages))
for i,p in enumerate(r.pages): print('=== page',i+1); print(p.extract_text())
" > $TMPDIR/supp.txt; wc $TMPDIR/supp.txt; cat $TMPDIR/supp.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Supplement present. Now the code repository and the dandiset description.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/Wahl-lab/Panzeri_ContralesionalStroke 2>&1 | tail -3; cd Panzeri_ContralesionalStroke && git log -1 --format='%H %cd' && find . -type f -not -path './.git/*' | head -100 && find . -type f -not -path './.git/*' | wc -l
```

```
1b598239495f3696f8d0725e50c3c82e24610eb0 Thu Aug 13 17:18:42 2026 +0000
./util/optional_import.py
./util/allen_masks_128x128.npz
./util/widefield/motion_correction.py
./util/widefield/image_processing.py
./util/allen_registration_gui.py
./util/nwb_export.py
./util/regression/SVDRidgeCV.py
./util/allen_utils.py
./util/pathfinding.py
./util/allenDorsalMapSplit.pkl
./util/plotting.py
./figures/SF5.ipynb
./figures/figure_5.ipynb
./figures/F2_SF4.ipynb
./figures/F1_SF1.ipynb
./figures/F3_F4_SF6_SF7.ipynb
./figures/SF10.ipynb
./schema/common_mice.py
./schema/mpanze_glm/ModelEvaluations.py
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s https://api.dandiarchive.org/api/dandisets/001635/ | python -c "import json,sys; d=json.load(sys.stdin); print(json.dumps({k:d[k] for k in ('identifier','most_recent_published_version','draft_version') if k in d},indent=1))"; curl -s https://api.dandiarchive.org/api/dandisets/001635/versions/draft/info/ | python -c "import json,sys; d=json.load(sys.stdin)['metadata']; print(d.get('name')); print(d.get('description')); print(d.get('assetsSummary',{}).get('numberOfSubjects'), d.get('assetsSummary',{}).get('approach'), d.get('assetsSummary',{}).get('measurementTechnique'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/Panzeri_ContralesionalStroke && cat README.md && wc -c figures/* schema/*/*.py util/*.py util/*/*.py | sort -n | tail -30
```

```
# Panzeri_ContralesionalStroke
Code repository supporting Panzeri et al. "Contralesional activity reflects compensation, while brainstem detour pathways support skilled motor recovery after stroke", submitted to Nature Communications. The code is published for transparency and reproducibility and is not directly executable.

The repository contains the following folders:
- schema: contains the schema definitions for a custom DataJoint database. The data pre-processing pipelines are implemented here
- util: additional utility code
- figures: Jupyter Notebooks which were used to generate the figures, and supplementary figures. See individual files for annotations regarding which code generates which individual panel
  2267 schema/mpanze_widefield_refactor/mpanze_widefield_refactor.py
  3413 schema/mpanze_widefield_refactor/Synchronisation.py
  4554 schema/mpanze_widefield_refactor/WidefieldSession.py
  4662 util/allen_registration_gui.py
  5404 util/pathfinding.py
  5723 schema/mpanze_glm/RidgeModel.py
  6317 schema/mpanze_exp_refactor/JoystickExperiment.py
  6358 schema/mpanze_paw_tracking_refactor/PawRecording.py
  7851 schema/mpanze_exp_refactor/JoystickReadouts.py
  7878 schema/mpanze_glm/ModelEvaluations.py
  8425 schema/mpanze_widefield_refactor/Registration.py
  9789 util/regression/SVDRidgeCV.py
 11713 util/allen_utils.py
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Panzeri_ContralesionalStroke && python - <<'EOF'
import json
for f in ['figures/F1_SF1.ipynb','figures/F2_SF4.ipynb']:
    nb=json.load(open(f))
    print('#################',f)
    for i,c in enumerate(nb['cells']):
        print(f'--- [{i}] {c["cell_type"]}')
        print(''.join(c['source']))
        for o in c.get('outputs',[]):
            if 'text' in o: print('OUT:', ''.join(o['text'])[:1500])
            elif 'data' in o and 'text/plain' in o['data']: print('OUT:', ''.join(o['data']['text/plain'])[:800])
EOF
```

```
<persisted-output>
Output too large (77.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/56b985f2-a2f0-45dc-8abe-347799289e56/tool-results/bfceocilu.txt

Preview (first 2KB):
################# figures/F1_SF1.ipynb
--- [0] markdown
## Utility and imports
--- [1] code
from schema import common_mice
from schema.mpanze_paw_tracking_refactor import mpanze_paw_tracking_refactor as pt
from schema.mpanze_exp_refactor import mpanze_exp_refactor as exp
from schema.mpanze_widefield_refactor import mpanze_widefield_refactor as wf
import numpy as np
from pathlib import Path
import pandas as pd
from datetime import datetime
from tqdm.autonotebook import tqdm
import warnings
import matplotlib.pyplot as plt
from matplotlib import rc
[... 51 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/56b985f2-a2f0-45dc-8abe-347799289e56/tool-results/bfceocilu.txt",
 "offset": 60,
 "limit": 900
}
```

```
60	
61	fontsize_small = 10
62	fontsize_medium = 12
63	fontsize_large = 14
64	
65	# define conversion factor from inches to cm for convenience
66	cm = 1/2.54 * 1.5 # (scale larger for Manuscript)
67	
68	# color palette for cohorts
69	group_colors = {'Sham':'#BBBBBB', 'Stroke':'#4477AA', 'Stroke + training':'#AA3377'}
70	--- [4] markdown
71	## Figure 1B - Example data
72	--- [5] code
73	session = dict(
74	    mouse_id = 64,
75	    days_from_stroke_norm = -2,
76	    wf_param_id=6
77	)
78	# fetch widefield stack
79	key = (exp.DaysFromStrokeNorm * wf.ImageProcessingParameters2 & session).fetch1("KEY")
[... 880 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/56b985f2-a2f0-45dc-8abe-347799289e56/tool-results/bfceocilu.txt; grep -n "^## \|^### \|lmer(\|emmeans(\|spearmanr(\|query(\"perf\|performance >\|#####\|adjust=\|p.adjust\|fdr\|BH\|subtract\|median()" $F | sed -n '1,400p'
```

```
1:################# figures/F1_SF1.ipynb
3:## Utility and imports
71:## Figure 1B - Example data
219:## Figure 1D - lesion size
292:## Datasets
294:### grasp onset-offset delimited - task limb
315:    .epoch_features(subtract_baseline=False, labels_to_include=labels_to_include)
337:### grasp onset-offset delimited - support limb
397:### Movement rates and performance
488:### Experimental info
526:### Supplementary figure 1C - support limb movements
531:# df_stats[feature] = df_stats[feature] - df_stats.query("phase=='Pre'")[feature].groupby("mouse_id").median()
537:    model = lme4.lmer(f"{feature} ~ p * 1 + g + (1 | mouse_id)", data=df_stats.reset_index())
540:    # model = lme4.lmer(f"accuracy ~ p * g + (1 | mouse_id)", data=df_stats.reset_index())
544:    emm = emmeans.emmeans(model, stats.formula(formula), adjust='bonferroni')
616:### Supplementary figure 1C - support limb fine motor features
632:        model = lme4.lmer(f"{feature_to_test} ~ 1 + p * g + (1 | mouse_id / d)", data=df_stats.reset_index())
635:        emm_groups_at_phase = emmeans.emmeans(model, stats.formula("pairwise ~ g | p"), adjust='bonferroni')
711:### Figure 1J - correlations lesion size
726:df_onset_offset_ipsi_corr = df_onset_offset_ipsi_corr - df_onset_offset_ipsi_corr.query("day<0").groupby("mouse_id").median()
[... 40 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/56b985f2-a2f0-45dc-8abe-347799289e56/tool-results/bfceocilu.txt",
 "offset": 959,
 "limit": 920
}
```

```
959	
960	sns.boxplot(
961	    data = df_epoch_features.reset_index(),
962	    hue = "epoch_class",
963	    y = "bend_24_mean",
964	    palette = dict(rewarded="tab:blue", miss="tab:orange", other="tab:green"),
965	    ax = ax[2],
966	    showfliers = False,
967	    fill = False,
968	    legend=False,
969	    dodge=True,
970	    width=0.5,
971	    gap = 0.2
972	)
973	
974	# sns.stripplot(
975	#     data = df_epoch_features.reset_index(),
976	#     hue = "epoch_class",
977	#     y = feature,
978	#     palette = dict(rewarded="tab:blue", miss="tab:orange", other="tab:green"),
[... 874 more lines not kept]
```

**Agent**

Fig 1 and 2 code read; the Fig 1F to 1H main LMM cells are missing from the notebook (only support-limb versions). Now the ridge and histology notebooks.

**Agent calls Bash**

```bash
cd $TMPDIR/Panzeri_ContralesionalStroke && python - > $TMPDIR/nb2.txt <<'EOF'
import json
for f in ['figures/F3_F4_SF6_SF7.ipynb','figures/figure_5.ipynb','figures/SF5.ipynb','figures/SF10.ipynb']:
    nb=json.load(open(f))
    print('#################',f)
    for i,c in enumerate(nb['cells']):
        print(f'--- [{i}] {c["cell_type"]}')
        print(''.join(c['source']))
        for o in c.get('outputs',[]):
            if 'text' in o: print('OUT:', ''.join(o['text'])[:1500])
            elif 'data' in o and 'text/plain' in o['data']: print('OUT:', ''.join(o['data']['text/plain'])[:800])
EOF
wc -l $TMPDIR/nb2.txt; grep -n "^#####\|^## \|^### \|lmer(\|emmeans(\|spearmanr(\|pearsonr\|kruskal\|false_discovery\|adjust=\|query(\"day<0\|mouse_id >\|mouse_id>\|response_window\|anova\|ols(\|multipletests\|mannwhitney" $TMPDIR/nb2.txt
```

```
2993 /tmp/claude-1001/nb2.txt
1:################# figures/F3_F4_SF6_SF7.ipynb
3:## Imports and utility
100:## figure 3B, C
112:    & "mouse_id > 37"
213:### figure 3C
283:### figure 3B
296:    & "mouse_id > 40"
447:## supplementary figure 6A
477:        & "mouse_id > 40"
494:        & "mouse_id > 40"
557:## supplementary figure 6B
574:        & "mouse_id > 37"
594:        & "mouse_id > 37"
625:        & "mouse_id > 37"
665:        model = lme4.lmer('y ~ 1 + g * p + (1|mouse_id)', data=df_roi.reset_index())
667:        emm = emmeans.emmeans(model, stats.formula(formula), adjust="none")
677:from scipy.stats import false_discovery_control
679:df_results_roi["p_adj"] = false_discovery_control(df_results_roi["p.value"], method='bh')
800:## supplementary figure 6C-F
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 100,212p $TMPDIR/nb2.txt; echo ......; sed -n 283,446p $TMPDIR/nb2.txt
```

```
## figure 3B, C
--- [6] code
wf_param_id = 6
model_id = 94
# model_id = 131
frames_map = np.array([-10, -5, 0, 5, 10, 15, 20, 25, 30])

keys = (
    glm.RidgeModelFit2
    * exp.DaysFromStrokeNorm
    * exp.ExperimentalPhase
    * exp.StrokeGroup.proj(stroke_group="group")
    & "mouse_id > 37"
    & dict(wf_param_id=wf_param_id, model_id=model_id)
    & "phase='Expert'"
    & [f"days_from_stroke_norm = {d}" for d in [-3, -2, -1, 3, 7, 14, 21, 28]]
    & "stroke_group != 'Learning'"
).fetch("KEY")
print(f"Found {len(keys)} sessions.")

[... 259 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1084,1365p $TMPDIR/nb2.txt; echo .....; sed -n 1477,1550p $TMPDIR/nb2.txt
```

```
## figure 4 A,B,C + Supplementary figure 7A
--- [25] code
# fetch post stroke data - maps
wf_param_id = 6
model_id = 94
window_response = np.arange(0, 20)

keys = (
    glm.SegmentedPredictions
    * exp.DaysFromStrokeNorm
    * exp.ExperimentalPhase
    * exp.StrokeGroup.proj(stroke_group="group")
    & "mouse_id > 40"
    & dict(wf_param_id=wf_param_id, model_id=model_id)
    & "phase!='Learning'"
    & [f"days_from_stroke_norm = {d}" for d in [-3, -2, -1, 3, 7, 14, 21, 28]]
    & "stroke_group != 'Learning'"
).fetch("KEY")
print(f"Found {len(keys)} sessions.")

[... 338 more lines not kept]
```

**Agent**

Now the ridge regression implementation.

**Agent calls Bash**

```bash
cd $TMPDIR/Panzeri_ContralesionalStroke && cat util/regression/SVDRidgeCV.py | head -150; grep -n "alpha\|KFold\|cv\|n_splits\|shuffle\|lag\|permut\|r2\|class \|def " schema/mpanze_glm/RidgeModelFit2.py schema/mpanze_glm/RidgeModel.py | head -120
```

```
from sklearn.linear_model import Ridge
from sklearn.model_selection import KFold, GridSearchCV, cross_validate
from sklearn.metrics import r2_score, make_scorer
import numpy as np

class SVDRidgeCV():
    def __init__(self, u, X, Y, res_out, alphas, n_folds=10, n_jobs=-1, fit_intercept=False):
        """
        Initialize SVDRidgeCV object.
        params:
        u : ndarray
            2D array of shape (n_pixels, n_components)
            Spatial transformation matrix from SVD space to image space
        X : ndarray-like
            Design matrix of shape (n_frames, n_regressors)
        Y : ndarray-like
            Target matrix of shape (n_frames, n_components)
        res_out : tuple
            Output resolution of the spatial maps (height, width)
        alphas : ndarray-like
[... 212 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1551,1980p $TMPDIR/nb2.txt | grep -v "^\s*$" | head -300
```

```
################# figures/figure_5.ipynb
--- [0] code
import os
import math
from collections import defaultdict
from typing import Dict, Tuple, List, Optional
import csv
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import Normalize
from matplotlib.backends.backend_pdf import PdfPages
# define paths for datasets
data_root = r"/path/to/slice/data"
norm_file = r"/path/to/normalization.csv"
group_file = r"/path/to/groups.csv"
stroke_sides = r"/path/to/stroke_sides.csv"
output_folder = r"/path/to/output"
--- [1] markdown
## Parameters from microscope
--- [2] code
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 2092,2300p $TMPDIR/nb2.txt | grep -v "^\s*$" | head -170
```

```
###  Coordinate-based, ipsi only 300ms window
--- [8] code
# create coordinate matrix for all epochs
window_size = int(300 * 150 / 1000) # 300 ms window at 150 Hz
window_pre = int(50 * 150 / 1000)  # 50 ms pre
print(f"Using window size of {window_size} frames ({window_size/150*1000:.1f} ms)")
keys = (
    pt.MovementSegmentation
    * exp.DaysFromStrokeNorm
    * exp.ExperimentalPhase
    * exp.StrokeGroup.proj(stroke_group='group')
    & "phase != 'Learning'"
    & "stroke_group != 'Learning'"
    & [f"days_from_stroke_norm = {d}" for d in [-3, -2, -1, 3, 7, 14, 21, 28]]
    & "mouse_id > 37"
).fetch("KEY")
print(f"Found {len(keys)} sessions")
# iterate over keys
index = []
row = []
[... 150 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Panzeri_ContralesionalStroke && grep -n "threshold\|min_duration\|still\|def \|params\|quiet" schema/mpanze_paw_tracking_refactor/Segmentation.py | head -80; echo ....; grep -n "baseline\|still\|quiet" schema/mpanze_widefield_refactor/ImageProcessing2.py | head -30
```

```
30:    v_thresh                : float         # velocity threshold
32:    prominence              : float         # prominence threshold for sub-epoch detection
34:    min_duration            : float         # minimum duration of epochs in seconds
38:        dict(pt_seg_id=0, savgol_window=0.075, savgol_order=2, v_thresh=5, structure=0.075, min_distance=0.050, min_duration=0.05, prominence=7.5, post_reward_time=0.75),
54:        def epoch_features(self, subtract_baseline=False, labels_to_include=None):
65:        def epoch_features_1(self, subtract_baseline=False, labels_to_include=None):
111:        def sub_epoch_features(self, subtract_baseline=False, labels_to_include=None):
122:        def sub_epoch_features_1(self, subtract_baseline=False, labels_to_include=None):
178:        def plot_skeleton(self, ax=None, lw=1, alpha=.5, cmap='winter', skip=1, joystick=True):
212:        def _plot_skeleton(x_labels, y_labels, ax, lw, alpha, color):
239:    def make(self, key):
241:        params = (MovementSegmentationParams & key).fetch1()
260:            savgol_window = int(params["savgol_window"] * fps)
261:            v = savgol_filter(v, window_length=savgol_window, polyorder=params["savgol_order"])
265:            structure = int(params["structure"] * fps)
266:            v_thresh = params["v_thresh"]
271:            epoch_frames = epoch_frames[epoch_durations >= params["min_duration"]]
272:            epoch_times = epoch_times[epoch_durations >= params["min_duration"]]
275:            min_distance = int(params["min_distance"] * fps)
276:            prominence = params["prominence"]
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/Panzeri_ContralesionalStroke && grep -n "class \|epoch_class\|rewarded\|start_time\|def make" schema/mpanze_glm/Regressor.py | head -60; grep -n "model_id\|94" schema/mpanze_glm/RidgeModel.py | head
```

```
23:class Regressor(dj.Lookup):
35:        ('TaskLimb0', 'Event regressor representing task (ipsi) limb onsets and offsets', 'event', 2, 'mpanze_paw_tracking_refactor', 'MovementSegmentation.Epoch', 'start_time, end_time'),
36:        ('TaskLimbOnsets', 'Event regressor representing task (ipsi) limb onsets only', 'event', 1, 'mpanze_paw_tracking_refactor', 'MovementSegmentation.Epoch', 'start_time'),
38:        ('SupportLimb0', 'Event regressor representing support (contra) limb onsets and offsets', 'event', 2, 'mpanze_paw_tracking_refactor', 'MovementSegmentation.Epoch', 'start_time, end_time'),
39:        ('SupportLimbOnsets', 'Event regressor representing support (contra) limb onsets only', 'event', 1, 'mpanze_paw_tracking_refactor', 'MovementSegmentation.Epoch', 'start_time'),
41:        ('RewardedTaskLimb0', 'Event regressor representing rewarded task (ipsi) limb onsets and offsets', 'event', 2, 'mpanze_paw_tracking_refactor', 'MovementSegmentation.Epoch', 'start_time, end_time'),
42:        ('RewardedTaskLimbOnsets', 'Event regressor representing rewarded task (ipsi) limb onsets only', 'event', 1, 'mpanze_paw_tracking_refactor', 'MovementSegmentation.Epoch', 'start_time'),
43:        ('RewardedTaskLimbOffsets', 'Event regressor representing rewarded task (ipsi) limb offsets only', 'event', 1, 'mpanze_paw_tracking_refactor', 'MovementSegmentation.Epoch', 'end_time'),
44:        ('MissTaskLimb0', 'Event regressor representing missed task (ipsi) limb onsets and offsets', 'event', 2, 'mpanze_paw_tracking_refactor', 'MovementSegmentation.Epoch', 'start_time, end_time'),
45:        ('MissTaskLimbOnsets', 'Event regressor representing missed task (ipsi) limb onsets only', 'event', 1, 'mpanze_paw_tracking_refactor', 'MovementSegmentation.Epoch', 'start_time'),
47:        ('OtherTaskLimb0', 'Event regressor representing other task (ipsi) limb onsets and offsets', 'event', 2, 'mpanze_paw_tracking_refactor', 'MovementSegmentation.Epoch', 'start_time, end_time'),
48:      
[... 28 more lines not kept]
```

**Agent**

I have what I need from the code. Checking the claims schema the checker enforces.

**Agent calls Bash**

```bash
sed -n 1,80p tools/claims_check.py; ls schemas 2>/dev/null; grep -rl "claims" schemas 2>/dev/null | head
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

[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:6000])"
```

```
{
 "$schema": "https://json-schema.org/draft/2020-12/schema",
 "title": "Claims proposed for one target (a dataset and one of its papers)",
 "description": "Draft. To be revised after the pilot.",
 "type": "object",
 "additionalProperties": false,
 "required": [
  "schema_version",
  "paper",
  "claims"
 ],
 "properties": {
  "schema_version": {
   "const": 2
  },
  "dataset": {
   "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
   "type": "object",
   "additionalProperties": false,
   "required": [
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[6000:])"
```

```
required": [
        "where"
       ]
      }
     }
    ]
   }
  },
  "checks": {
   "description": "Checks of the claims file against the paper by a second reader (docs/protocol.md, Reader, step 5), oldest first. The file is ready for an attempt when the last says so.",
   "type": "array",
   "items": {
    "type": "object",
    "additionalProperties": false,
    "required": [
     "date",
     "kind",
     "ready"
    ],
    "properties": {
[... 133 more lines not kept]
```

**Agent**

I have the paper, supplement, and code read. Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/panzeri-2025.yaml",
 "content": "# Claims for Panzeri, Thiem, Hoffmann, Schillinger, Barapatre, Musall, Helmchen & Wahl (2025),\n# \"Contralesional activity reflects compensation, while brainstem detour pathways support skilled\n# motor recovery after stroke\", tested on dandiset 001635.\n#\n# Provenance: written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"),\n# 2026-12-13, protocol pilot-20 as stated in docs/protocol.md (Reader).\n#\n# Text read: the bioRxiv preprint doi:10.1101/2025.11.24.690099 (posted November 26, 2025), full\n# text from the bioRxiv HTML (paper/10.1101-2025.11.24.690099.txt: Results, figure legends,\n# Discussion, Methods), and the supplement (supp-media-1.pdf: Tables S1 and S2, Figures S1 to S5\n# legends). The equations of the Methods (hemodynamic correction, dF/F, the R model formula) are\n# images missing from the text; the PDF of the main text is not under paper/. Table S1 labels its\n# rows by panel letters shifted by one from the figures (its \"1E (middle)\" is the reward rate of\n# Figure 1F, its \"1F\" rows are the grasp features of Figure 1H, its \"S1F (right)\" is Figure S1D);\n# the rows are matched to panels here by their order and content.\n#\n# Code read: https://github.com/Wahl-lab/Panzeri_ContralesionalStroke at commit\n# 1b598239495f3696f8d0725e50c3c82e24610eb0 (DataJoint schema for preprocessing, ridge regression\n# in util/regression/SVDRidgeCV.py and schema/mpanze_glm, and figure notebooks F1_SF1, F2_SF4,\n# F3_F4_SF6_SF7, SF5 (matched movements, Figure S3 of the paper), figure_5 (brainstem heatmaps)).\n# The README says it is not directly executable. The notebooks hold the Figure 1 support-limb\n# models (Figure S1C, S1D) and the Figure 1I correlations, but not the cells for the Figure 1F, 1G\n# and 1H group comparisons, nor the Kruskal-Wallis, ANOVA and correlation tests of Figures 5 and 6.\n#\n# Data the paper used. 21 mice (GP5.17 Thy1-GCaMP6f), head-fixed, pulling a joystick after an\n# 8 kHz cue; 100 trials per session; reward for a 10 mm deflection within 5 s. Task limb is the\n# preferred forelimb, support limb the other (11 left-, 10 right-handed). Groups after expert\n# performance: Sham n=5, Stroke n=9, Rehab (stroke plus 4 extra training sessions a week from day\n# 8) n=7. Photothrombotic stroke over the sensorimotor cortex of the task limb (\"ipsilesional\").\n# Recorded sessions: pre-stroke (61 sessions; the code uses days -3, -2 and -1), and post-stroke\n# days 3 and 7 (\"Early\") and 14, 21 and 28 (\"Late\"); 163 sessions in all. The extra Rehab\n# training sessions are not compared (Methods, Experimental timeline). Per session: widefield\n# calcium imaging of dorsal cortex at 20 Hz per channel (470 nm GCaMP, 405 nm hemodynamic),\n# 128x128 pixels after binning, compressed to 100 SVD components; two 150 Hz paw cameras with\n# DeepLabCut keypoints (elbow, wrist, three per finger); joystick, cue and reward times. Per mouse\n# after the experiment: ex vivo MRI lesion volume (16 stroke mice), and BDA tracing from the\n# contralesional motor cortex counted in the corpus callosum, brainstem nuclei and cervical cord\n# (22 brains; Sham 6, Stroke 7 or 9, Rehab 7, as the legends give them). The dandiset is titled\n# with the paper and described as its data (21 subjects; behavioral and cell population imaging\n# approaches). Whether it holds the histology, MRI and pose estimates is for the author to find.\n#\n# Shared methods, cited where criteria use them.\n# M1 Grasps. Paw position is the mean of all keypoints; speed the norm of its derivative after a\n#   second order Savitzky-Golay filter of 75 ms (Methods, Analysis of motor behavior); onsets and\n#   offsets by a velocity threshold, which the code sets to 5 with a 50 ms minimum duration\n#   (Segmentation.py, MovementSegmentationParams pt_seg_id 0). A task-limb movement is \"rewarded\"\n#   when its onset immediately precedes a successful deflection; \"missed\" when it crosses the\n#   joystick without reward (Methods). Limb rotation is the mean angle of the fingers to the\n#   vertical, hand aperture the angle between first and last finger, finger bend the mean angle\n#   between knuckle-to-middle and middle-to-tip segments (Methods). Per grasp, rotation range is\n#   max minus min over the grasp, aperture and bend are means from onset to offset (Figure 1H\n#   legend; F1_SF1.ipynb computes them from a SLEAP-based table, MovementSegmentationSleap, where\n#   the Methods name DeepLabCut; the DeepLabCut keypoints are used, the other shown as a variant\n#   if the dataset holds both).\n# M2 Session measures. Accuracy is rewarded grasps over rewarded plus missed grasps, in % (Methods;\n#   F1_SF1.ipynb). Reward rate has two readings: (a) the Methods, task performance (% of rewarded\n#   trials) divided by session duration in s; (b) the code, `rewarded_rate`, the number of\n#   rewarded grasps divided by the end time of the last trial (F1_SF1.ipynb, Movement rates and\n#   performance). Both are computed; a claim on reward rate holds if it holds under either.\n# M3 Figure 1 group comparisons. Linear mixed model of the measure on group, phase and their\n#   interaction, random effects per mouse and day, lme4; pairwise group contrasts on estimated\n#   marginal means within each phase (emmeans), Bonferroni per model (Methods, Data management;\n#   Figure 1 legend). The formula is missing from the text and the Figure 1F to 1H cells are not in\n#   the code. The code's only Figure 1 models of this kind (Figure S1D) are\n#   `y ~ 1 + p * g + (1 | mouse_id / d)` on raw per-grasp values with the pre-stroke phase\n#   included, and `pairwise ~ g | p` with adjust='bonferroni' (three contrasts per phase); this\n#   is used for the per-grasp features of Figure 1H. For the per-session measures of 1F and 1G a\n#   day term nested in mouse has one level per row and cannot be fitted, so the readings are\n#   (a) `y ~ 1 + p * g + (1 | mouse_id)` on session values, pre-stroke included; (b) the same on\n#   session values minus each mouse's pre-stroke median, post-stroke sessions only. The code's\n#   Figure S1C model `y ~ p + g + (1 | mouse_id)` (no interaction) is shown as a variant.\n#   Contrasts are tested two-sided at Bonferroni-adjusted p < 0.05; confidence intervals are the\n#   emmeans 95% intervals.\n# M4 Widefield responses. dF/F in % per Allen ROI (Table S2, 14 ROIs per hemisphere), after\n#   alignment to the Allen atlas, with right-handed mice mirrored so the ipsilesional hemisphere\n#   is on the right (Methods). A response is the mean over 1 s from a rewarded grasp onset\n#   (Methods); the code takes the 20 frames from the onset frame and keeps grasps whose -5 to +5 s\n#   window lies inside the recording (F2_SF4.ipynb, Figure 2D-E). Each response has the median of\n#   that mouse's pre-stroke responses in the same ROI subtracted (code; \"relative to pre-stroke\n#   baseline\" in the legends). Per ROI, a linear mixed model `y ~ 1 + g * p + (1 | mouse_id / d)`\n#   on early and late grasps, unadjusted `pairwise ~ g | p` contrasts with their asymptotic 95%\n#   intervals, and Benjamini-Hochberg over all ROIs, contrasts and both phases (Figure 2 legend;\n#   F2_SF4.ipynb). In the code an ROI named \"_contra\" is contralateral to the task limb, so\n#   ipsilesional, and is \"_R\" in Table S1; \"_ipsi\" is contralesional and \"_L\". The code restricts\n#   Figures 2 to 4 to database mouse_id above 40; the paper reports all 21 mice, which is used.\n# M5 Ridge model. Per session, target the 100 SVD temporal components; regressors binary onsets\n#   of all task-limb movements, all support-limb movements, the cue and reward delivery, with\n#   lags of -3 to +3 s in single frames for the limbs and 0 to +3 s for cue and reward (Methods,\n#   Ridge Regression Models; RidgeModel.py lags -60 to 60 and -60 to 0 frames, np.roll(data, -i)).\n#   Ridge penalty by 5-fold cross-validation (Methods); the code uses contiguous unshuffled\n#   folds, alphas logspace(-3, 7, 50), an intercept, and variance-weighted R2 (SVDRidgeCV.py,\n#   RidgeModel.make_fullmodel_0). Predictions are cross-validated; a partitioned prediction is\n#   the design columns of one variable times their coefficients (Methods), to which the code\n#   adds the intercept (get_predictions_subset), which the pre-stroke subtraction of M4 removes.\n#   Unique explained variance is full-model R2 minus that of a model with the variable's onsets\n#   permuted in time before lagging (Methods; RidgeModelFit2.build_regressor). \"Task variables\"\n#   are cue plus reward (Figure 4 legend). Predicted responses are then treated as in M4.\n# M6 Activity and behavior correlations. Per session, the mean over its rewarded grasps of the\n#   M4 response in one ROI, against that session's reward rate or accuracy, Spearman, all groups\n#   pooled, early and late sessions separately (Figure 2F and 4D-F legends; F2_SF4.ipynb and\n#   F3_F4_SF6_SF7.ipynb). The behavior has two readings: (a) raw session values, as the code joins\n#   them; (b) session values minus the mouse's pre-stroke median, as the Figure 2F legend says\n#   \"values are relative to pre-stroke baseline\" and F1_SF1.ipynb computes such a table. A\n#   correlation claim holds when it holds under either; both are reported.\nschema_version: 2\npaper: doi:10.1101/2025.11.24.690099\nclaims:\n- id: fig1d-lesion-size\n  statement: Lesion volume did not differ significantly between Stroke and Rehab mice (1.96 ±\n    0.31 against 2.80 ± 0.36 mm3, p = 0.124).\n  source: Results, Large strokes impair skilled motor function, paragraph 2; Figure 1D\n  quote: >-\n    Ex-vivo MRI did not show a significant difference of stroke lesion size between animals with\n    and without rehabilitative training (lesion volume, Stroke: 1.96 ± 0.31 mm3, Rehab: 2.80 ±\n    0.36 mm3, p = 0.124, Figure 1D)\n  statistics:\n  - test: two-tailed independent samples t-test\n    p: 0.124\n    n: 9 Stroke and 7 Rehab mice\n  expected:\n  - quantity: Stroke mean lesion volume\n    value: 1.96\n    tolerance: 0.31\n    unit: mm3\n  - quantity: Rehab mean lesion volume\n    value: 2.80\n    tolerance: 0.36\n    unit: mm3\n  criterion: A claim of absence, judged on the paper's test, a two-tailed independent samples\n    t-test (scipy ttest_ind, equal variances, as in F1_SF1.ipynb) of per-mouse lesion volumes.\n    Reproduced when p >= 0.05; the means are within the stated SEM, which is computed as the\n    code does (np.std with ddof 0 over the square root of n).\n- id: fig1f-early-reward-rate-drop\n  statement: In the early post-stroke phase both stroke groups had a comparable, significant drop\n    in the rate of rewarded grasps relative to Sham (Stroke - Sham -0.070/s, Rehab - Sham\n    -0.068/s), with no difference between them.\n  source: Results, Large strokes impair skilled motor function, paragraph 3; Figure 1F\n  quote: >-\n    We found a significant and comparable drop in the rate of rewarded grasps for both stroke\n    groups relative to Sham in the early-post stroke phase (Stroke -Sham: −0.070s−1, 95% CI\n    [−0.094,−0.047], p<0.001; Rehab - Sham: −0.068s−1, 95% CI [−0.093,−0.044], p<0.001; Rehab –\n    Stroke: 0.002s−1, 95% CI [−0.019,0.023], p=1; linear mixed model, Figure 1F)\n  statistics:\n  - about: Stroke - Sham, early\n    test: linear mixed model, contrasts on estimated marginal means\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Bonferroni\n    ci:\n      level: 0.95\n      low: -0.094\n      high: -0.047\n      unit: 1/s\n    n: 163 sessions, 21 mice\n  - about: Rehab - Sham, early\n    test: linear mixed model, contrasts on estimated marginal means\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Bonferroni\n    ci:\n      level: 0.95\n      low: -0.093\n      high: -0.044\n      unit: 1/s\n  - about: Rehab - Stroke, early\n    test: linear mixed model, contrasts on estimated marginal means\n    p: 1\n    corrected: Bonferroni\n    ci:\n      level: 0.95\n      low: -0.019\n      high: 0.023\n      unit: 1/s\n  expected:\n  - quantity: Stroke - Sham reward rate, early\n    value: -0.070\n    tolerance: 0.024\n    unit: 1/s\n  - quantity: Rehab - Sham reward rate, early\n    value: -0.068\n    tolerance: 0.025\n    unit: 1/s\n  - quantity: Rehab - Stroke reward rate, early\n    value: 0.002\n    tolerance: 0.021\n    unit: 1/s\n  criterion: Reward rate per session under the readings of M2, compared by the model readings of\n    M3. Tolerances are the distance from each estimate to the farther bound of its printed 95%\n    interval. Reproduced when, under one combination of readings, both stroke groups are\n    significantly below Sham, Rehab and Stroke do not differ significantly, and the three\n    estimates are within tolerance; partially reproduced when the significance pattern holds but\n    an estimate is out of tolerance.\n- id: fig1f-late-rehab-recovers\n  statement: In the late post-stroke phase only the Rehab group recovered its reward rate to Sham\n    levels; Stroke stayed below Sham (-0.038/s) and Rehab was above Stroke (0.031/s).\n  source: Results, Large strokes impair skilled motor function, paragraph 3; Figure 1F\n  quote: >-\n    In the late post-stroke phase only the Rehab group, not the Stroke group, recovered to levels\n    comparable to the Sham group (Stroke - Sham:-0.038s−1, 95%CI [−0.060,−0.017], p<0.001; Rehab -\n    Sham: −0.007s−1, 95%CI [−0.030,0.015],p=1; Rehab - Stroke: 0.031s−1, 95% CI [0.012, 0.017],\n    p<0.001; linear mixed model, Figure 1F)\n  statistics:\n  - about: Stroke - Sham, late\n    test: linear mixed model, contrasts on estimated marginal means\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Bonferroni\n    ci:\n      level: 0.95\n      low: -0.060\n      high: -0.017\n      unit: 1/s\n  - about: Rehab - Sham, late\n    test: linear mixed model, contrasts on estimated marginal means\n    p: 1\n    corrected: Bonferroni\n    ci:\n      level: 0.95\n      low: -0.030\n      high: 0.015\n      unit: 1/s\n  - about: Rehab - Stroke, late (the printed interval does not contain the estimate)\n    test: linear mixed model, contrasts on estimated marginal means\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Bonferroni\n    ci:\n      level: 0.95\n      low: 0.012\n      high: 0.017\n      unit: 1/s\n  expected:\n  - quantity: Stroke - Sham reward rate, late\n    value: -0.038\n    tolerance: 0.022\n    unit: 1/s\n  - quantity: Rehab - Sham reward rate, late\n    value: -0.007\n    tolerance: 0.023\n    unit: 1/s\n  - quantity: Rehab - Stroke reward rate, late\n    value: 0.031\n    tolerance: 0.019\n    unit: 1/s\n  criterion: As fig1f-early-reward-rate-drop, for the late phase. The printed interval for Rehab -\n    Stroke, [0.012, 0.017], excludes its estimate 0.031 and is taken as a misprint; its tolerance\n    is the distance to the lower bound, 0.019. Reproduced when, under one combination of the M2\n    and M3 readings, Stroke is significantly below Sham, Rehab does not differ from Sham, Rehab\n    is significantly above Stroke, and the estimates are within tolerance; partially reproduced\n    when the significance pattern holds with an estimate out of tolerance. Table S1 (row \"1E\n    (middle)\") lists the late Sham against Rehab contrast as p < 0.001, against the main text's\n    p = 1; this is reported, and the main text is followed.\n- id: fig1g-late-accuracy-rehab\n  statement: In the late post-stroke phase Rehab mice grasped more accurately than both Sham\n    (9.85%) and Stroke (11.5%) mice.\n  source: Results, Large strokes impair skilled motor function, paragraph 3; Figure 1G\n  quote: >-\n    mice that underwent physical training displayed a higher grasping accuracy (see Methods) in\n    the late post-stroke phase, relative to both Sham and Stroke groups (Rehab - Sham: 9.85%,\n    95%CI [3.31,16.4], p=0.001; Rehab - Stroke: 11.5%, 95%CI [5.83,17.3], p<0.001; linear mixed\n    model, Figure 1G)\n  statistics:\n  - about: Rehab - Sham, late\n    test: linear mixed model, contrasts on estimated marginal means\n    p: 0.001\n    corrected: Bonferroni\n    ci:\n      level: 0.95\n      low: 3.31\n      high: 16.4\n      unit: '%'\n    n: 163 sessions, 21 mice\n  - about: Rehab - Stroke, late\n    test: linear mixed model, contrasts on estimated marginal means\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Bonferroni\n    ci:\n      level: 0.95\n      low: 5.83\n      high: 17.3\n      unit: '%'\n  expected:\n  - quantity: Rehab - Sham accuracy, late\n    value: 9.85\n    tolerance: 6.55\n    unit: '%'\n  - quantity: Rehab - Stroke accuracy, late\n    value: 11.5\n    tolerance: 5.8\n    unit: '%'\n  criterion: Accuracy per session as in M2, compared by the model readings of M3. Reproduced when,\n    under one model reading, both late contrasts are significantly positive and within\n    tolerance (distance to the farther interval bound); partially reproduced when both are\n    significantly positive but one is out of tolerance.\n- id: fig1h-rotation-rehab\n  statement: Training had a positive effect only on proximally driven limb rotation, with a larger\n    rotation range in Rehab than in Sham mice (11.9 degrees) in the late phase.\n  source: Results, Large strokes impair skilled motor function, paragraph 4; Figure 1H left; Table\n    S1 row \"1F (left)\"\n  quote: >-\n    detected a positive effect of the training in the Rehab group only for proximally driven limb\n    rotations (Rehab - Sham: 11.9°, 95%CI [2.92,21.0], p=0.004; linear mixed model, Figure 1H\n    left)\n  statistics:\n  - test: linear mixed model, contrasts on estimated marginal means\n    p: 0.004\n    corrected: Bonferroni\n    ci:\n      level: 0.95\n      low: 2.92\n      high: 21.0\n      unit: degrees\n    n: 14115 grasps, 21 mice\n  expected:\n    quantity: Rehab - Sham rotation range, late\n    value: 11.9\n    tolerance: 9.1\n    unit: degrees\n  criterion: Rotation range per rewarded grasp (M1), the M3 per-grasp model. The text does not\n    name the phase; Table S1 gives p = 0.004 for \"Late, sham vs. stroke + training\" in the row\n    matching Figure 1H left, so the late phase is used. Reproduced when the late Rehab - Sham\n    contrast is significantly positive and within tolerance; partially reproduced when\n    significant but out of tolerance.\n- id: fig1h-aperture-deficit\n  statement: A chronic distal deficit in hand aperture persisted in both stroke groups late after\n    stroke (Stroke - Sham 7.27 degrees, Rehab - Sham 9.20 degrees).\n  source: Results, Large strokes impair skilled motor function, paragraph 4; Figure 1H middle\n  quote: >-\n    We detected an impaired aperture of the hand (Late Stroke - Sham: 7.27°, 95%CI [2.32,12.2],\n    p=0.001; Late Rehab - Sham: 9.20°, 95%CI [4.03,14.4],p<0.01; linear mixed model, Figure 1H\n    middle)\n  statistics:\n  - about: Stroke - Sham, late\n    test: linear mixed model, contrasts on estimated marginal means\n    p: 0.001\n    corrected: Bonferroni\n    ci:\n      level: 0.95\n      low: 2.32\n      high: 12.2\n      unit: degrees\n    n: 14115 grasps, 21 mice\n  - about: Rehab - Sham, late\n    test: linear mixed model, contrasts on estimated marginal means\n    p: 0.01\n    p_relation: \"<\"\n    corrected: Bonferroni\n    ci:\n      level: 0.95\n      low: 4.03\n      high: 14.4\n      unit: degrees\n  expected:\n  - quantity: Stroke - Sham hand aperture, late\n    value: 7.27\n    tolerance: 4.95\n    unit: degrees\n  - quantity: Rehab - Sham hand aperture, late\n    value: 9.20\n    tolerance: 5.2\n    unit: degrees\n  criterion: Mean hand aperture per rewarded grasp (M1), the M3 per-grasp model. Reproduced when\n    both late contrasts are significant, positive, and within tolerance; partially reproduced\n    when one holds.\n- id: fig1h-finger-bend-deficit\n  statement: Finger bending was decreased late after stroke (Stroke - Sham -5.97 degrees, and a\n    second contrast of -9.26 degrees that the text labels Rehab - Stroke).\n  source: Results, Large strokes impair skilled motor function, paragraph 4; Figure 1H right;\n    Table S1 row \"1F (right)\"\n  quote: >-\n    a decreased capacity to bend fingers (Late Stroke-Sham: −5.97°, 95%CI [−11.8,−0.15], p=0.042;\n    Late Rehab -Stroke: −9.26°, 95%CI [−15.3,−3.19], p<0.001; linear mixed model, Figure 1H right)\n  statistics:\n  - about: Stroke - Sham, late\n    test: linear mixed model, contrasts on estimated marginal means\n    p: 0.042\n    corrected: Bonferroni\n    ci:\n      level: 0.95\n      low: -11.8\n      high: -0.15\n      unit: degrees\n    n: 14115 grasps, 21 mice\n  - about: second late contrast, labelled Rehab - Stroke in the text\n    test: linear mixed model, contrasts on estimated marginal means\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Bonferroni\n    ci:\n      level: 0.95\n      low: -15.3\n      high: -3.19\n      unit: degrees\n  expected:\n  - quantity: Stroke - Sham finger bend, late\n    value: -5.97\n    tolerance: 5.83\n    unit: degrees\n  - quantity: second late finger bend contrast\n    value: -9.26\n    tolerance: 6.07\n    unit: degrees\n  criterion: Mean finger bend per rewarded grasp (M1), the M3 per-grasp model. The second\n    contrast has two readings, (a) Rehab - Stroke as the text prints it, (b) Rehab - Sham, as\n    Table S1 lists \"Late, sham vs. stroke + training\" at p < 0.001 and no Stroke against Rehab\n    contrast, and the paragraph describes a deficit in both stroke groups. Reproduced when\n    Stroke - Sham is significantly negative and within tolerance and, under one reading, the\n    second contrast is too; partially reproduced when one of the two holds.\n- id: fig1i-early-feature-correlations\n  statement: In the early phase, changes in rotation range, hand aperture and finger bend relative\n    to pre-stroke each correlated with the rate of rewarded trials (Spearman r = 0.47, -0.47 and\n    0.50).\n  source: Results, Large strokes impair skilled motor function, paragraph 4; Figure 1I\n  quote: >-\n    Changes in fine motor parameters correlated with the rate of rewarded trials in the early\n    phase (rotation range: Spearman r=0.47, p=0.003; hand aperture: Spearman r=−0.47, p=.0003;\n    finger bend: Spearman r: 0.50, p=.001\n  statistics:\n  - about: rotation range, early\n    test: Spearman correlation\n    statistic: r = 0.47\n    p: 0.003\n    n: 99 sessions, 21 mice (all phases)\n  - about: hand aperture, early\n    test: Spearman correlation\n    statistic: r = -0.47\n    p: 0.0003\n  - about: finger bend, early\n    test: Spearman correlation\n    statistic: r = 0.50\n    p: 0.001\n  expected:\n  - quantity: Spearman r, rotation range against performance, early\n    value: 0.47\n    tolerance: 0.047\n  - quantity: Spearman r, hand aperture against performance, early\n    value: -0.47\n    tolerance: 0.047\n  - quantity: Spearman r, finger bend against performance, early\n    value: 0.50\n    tolerance: 0.05\n  criterion: Per session, the mean over rewarded grasps of each feature minus the mouse's median\n    pre-stroke grasp value (Figure 1I legend; F1_SF1.ipynb, \"Figure 1J - correlations with motor\n    features\"), against the session's task outcome, Spearman, early sessions of all groups\n    pooled. The outcome has readings (a) reward rate (text and legend), under both M2 readings;\n    (b) task performance in % with sessions of performance above 5% only, as the code does\n    (perf_to_test = \"performance\", query \"performance > 5\"). Outcome values are raw, as in the\n    code; the legend's per-mouse normalization is shown as a variant. Reproduced when, under one\n    reading, all three correlations have p < 0.05 with the reported signs and r within\n    tolerance; partially reproduced when the signs and significance hold with r out of\n    tolerance, or two of three hold.\n- id: fig1i-late-only-rotation\n  statement: In the late phase only limb rotation range correlated with task performance\n    (Spearman r = 0.40), suggesting mice performed the task despite chronic distal impairment.\n  source: Results, Large strokes impair skilled motor function, paragraph 4; Figure 1I\n  quote: >-\n    But only the limb rotation was correlated to improved performance in the lever-pressing task,\n    indicated as increase in rewarded trials (rotation range: Spearman r:0.40, p=0.001\n  statistics:\n  - about: rotation range, late\n    test: Spearman correlation\n    statistic: r = 0.40\n    p: 0.001\n  expected:\n    quantity: Spearman r, rotation range against performance, late\n    value: 0.40\n    tolerance: 0.04\n  criterion: As fig1i-early-feature-correlations, on late sessions. Reproduced when, under one\n    reading, rotation range correlates at p < 0.05 with r within tolerance and neither hand\n    aperture nor finger bend correlates at p < 0.05; partially reproduced when rotation holds\n    and one of the others also correlates.\n  depends_on:\n  - fig1i-early-feature-correlations\n- id: figs1cd-support-limb-unchanged\n  statement: Support-limb fine motor features and movement rates showed no major changes across\n    Sham, Stroke and Rehab over the experiment.\n  source: Results, Large strokes impair skilled motor function, paragraph 4; Figure S1C and S1D;\n    Table S1 row \"S1F (right)\"\n  quote: >-\n    Inspection of the same fine motor metrics for support limb movements, as well as\n    quantifications of movement rates, did not show major modifications in the use of the support\n    limb (Sham versus Stroke versus Rehab group, Supplementary Figure 1C, D)\n  criterion: Judged on the paper's tests as F1_SF1.ipynb runs them. Movement rate is the number of\n    support-limb movements per session divided by the end time of the last trial, modelled as\n    `y ~ p * 1 + g + (1 | mouse_id)` with Bonferroni pairwise group contrasts per phase (Figure\n    S1C cell). Rotation range, hand aperture and finger bend of the support limb over each\n    rewarded task-limb grasp window are modelled as `y ~ 1 + p * g + (1 | mouse_id / d)` with\n    Bonferroni contrasts (Figure S1D cell). Table S1 itself lists two significant late\n    contrasts for one support-limb feature (Sham against Stroke p = 0.006, Sham against Rehab p\n    = 0.047, row \"S1F (right)\", the third panel by order, finger bend). Reproduced when no\n    post-stroke group contrast is significant for movement rate, rotation range or hand\n    aperture; not reproduced when any is. Finger bend is reported against Table S1. Effect sizes\n    are given either way.\n- id: figs1ef-lesion-size-unrelated\n  statement: Stroke lesion size was not related to motor kinematics or task outcomes early or late\n    after stroke.\n  source: Results, Large strokes impair skilled motor function, paragraph 4; Figure S1E and S1F\n  quote: There was also no relation between stroke lesion size and distinct motor kinematics early\n    or late after stroke (Supplementary Figure 1E, F)\n  criterion: A claim of absence, on the paper's test, Spearman correlation at p < 0.05 (Figure S1E\n    and S1F legends), over the 16 stroke mice. Per mouse and phase, the mean of grasp features\n    (rotation range, aperture, bend) minus the mouse's pre-stroke median, and the mean of\n    session reward rate and accuracy minus the pre-stroke median (F1_SF1.ipynb, \"Figure 1J\"\n    cells), against lesion volume, early and late separately. Reproduced when none of the ten\n    correlations has p < 0.05; not reproduced when any does; all r reported.\n- id: fig2d-ipsilesional-m1-early-decrease\n  statement: In the early post-stroke phase, responses of ipsilesional M1 during rewarded grasps\n    were lower than in Sham in both stroke groups (Stroke - Sham -0.611%, Rehab - Sham -0.732%).\n  source: Results, Contralesional cortical activity is enhanced, paragraph 1; Figure 2D top\n  quote: >-\n    Compared to the Sham group, we found decreased post-stroke cortical responses during rewarded\n    grasps in the ipsilesional primary motor cortex (M1) in both stroke groups in the early\n    (Stroke-Sham: −0.611%, 95%CI [−0.885,−0.336], p<0.001; Rehab - Sham: −0.732%, 95%CI\n    [−1.02,−0.445], p<0.001; linear mixed model, Figure 2D top)\n  statistics:\n  - about: Stroke - Sham, early, ipsilesional M1\n    test: linear mixed model, contrasts on estimated marginal means\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Benjamini-Hochberg\n    ci:\n      level: 0.95\n      low: -0.885\n      high: -0.336\n      unit: '% dF/F'\n    n: 8112 grasps, 21 mice\n  - about: Rehab - Sham, early, ipsilesional M1\n    test: linear mixed model, contrasts on estimated marginal means\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Benjamini-Hochberg\n    ci:\n      level: 0.95\n      low: -1.02\n      high: -0.445\n      unit: '% dF/F'\n  expected:\n  - quantity: Stroke - Sham ipsilesional M1 response, early\n    value: -0.611\n    tolerance: 0.275\n    unit: '% dF/F'\n  - quantity: Rehab - Sham ipsilesional M1 response, early\n    value: -0.732\n    tolerance: 0.288\n    unit: '% dF/F'\n  criterion: Responses and model as in M4, ROI MOp ipsilesional (MOp_contra in the code).\n    Reproduced when both early contrasts are negative with Benjamini-Hochberg p < 0.05 and within\n    tolerance (distance to the farther interval bound); partially reproduced when both are\n    significant and one is out of tolerance.\n- id: fig2d-ipsilesional-m1-late-decrease\n  statement: Ipsilesional M1 responses stayed lower in the late phase (Stroke - Sham -0.484%, and a\n    second contrast of -0.441% that the text labels Rehab - Stroke).\n  source: Results, Contralesional cortical activity is enhanced, paragraph 1; Figure 2D top;\n    Table S1 rows \"(MOp_R) Late\"\n  quote: >-\n    and late post-stroke phases (Stroke-Sham: −0.484%, 95%CI [−0.752,−0.216], p=0.004; Rehab -\n    Stroke: −0.441%, 95%CI [−0.722,−0.161], p=0.013; linear mixed model, Figure 2D top)\n  statistics:\n  - about: Stroke - Sham, late, ipsilesional M1\n    test: linear mixed model, contrasts on estimated marginal means\n    p: 0.004\n    corrected: Benjamini-Hochberg\n    ci:\n      level: 0.95\n      low: -0.752\n      high: -0.216\n      unit: '% dF/F'\n  - about: second late contrast, labelled Rehab - Stroke in the text\n    test: linear mixed model, contrasts on estimated marginal means\n    p: 0.013\n    corrected: Benjamini-Hochberg\n    ci:\n      level: 0.95\n      low: -0.722\n      high: -0.161\n      unit: '% dF/F'\n  expected:\n  - quantity: Stroke - Sham ipsilesional M1 response, late\n    value: -0.484\n    tolerance: 0.268\n    unit: '% dF/F'\n  - quantity: second late ipsilesional M1 contrast\n    value: -0.441\n    tolerance: 0.281\n    unit: '% dF/F'\n  criterion: As fig2d-ipsilesional-m1-early-decrease, late phase. The second contrast has two\n    readings, (a) Rehab - Stroke as printed, (b) Rehab - Sham, as Table S1 lists \"(MOp_R) Late,\n    Sham vs. Stroke + training\" at p = 0.013 and no Stroke against Rehab row for MOp_R.\n    Reproduced when Stroke - Sham holds (negative, BH p < 0.05, within tolerance) and, under one\n    reading, the second contrast does too; partially reproduced when one holds.\n- id: fig2d-contralesional-m1-late-rehab\n  statement: Late after stroke contralesional M1 responses increased, significantly only in Rehab\n    mice (Rehab - Stroke 0.360%).\n  source: Results, Contralesional cortical activity is enhanced, paragraph 1; Figure 2D; Table S1\n    rows \"(MOp_L)\"\n  quote: >-\n    we measured increased activity in the late post-stroke phase in contralesional M1, which was\n    only significant in mice with intense rehabilitative training (Rehab versus Stroke group:\n    0.360%, 95% CI [0.195, 0.523], p<0.001; linear mixed model, Figure 2D)\n  statistics:\n  - test: linear mixed model, contrasts on estimated marginal means\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Benjamini-Hochberg\n    ci:\n      level: 0.95\n      low: 0.195\n      high: 0.523\n      unit: '% dF/F'\n  expected:\n    quantity: Rehab - Stroke contralesional M1 response, late\n    value: 0.360\n    tolerance: 0.165\n    unit: '% dF/F'\n  criterion: Responses and model as in M4, ROI MOp contralesional (MOp_ipsi in the code).\n    Reproduced when the late Rehab - Stroke contrast is positive with BH p < 0.05 and within\n    tolerance, and the late Stroke - Sham contrast is not significant; partially reproduced when\n    Rehab - Stroke is significant and positive but out of tolerance, or Stroke - Sham is also\n    significant.\n- id: fig2e-rehab-sensorimotor-maps\n  statement: Late after stroke, Rehab mice had enhanced responses in contralesional sensorimotor\n    and premotor areas compared with Stroke mice.\n  source: Results, Contralesional cortical activity is enhanced, paragraph 1; Figure 2E; Table S1\n    rows \"2D - E\"\n  quote: >-\n    found enhanced cortical activity in the rehabilitation group for all sensorimotor and\n    premotor areas compared to Sham or Stroke animals without further motor training,\n    particularly in the chronic, late stage after stroke (Figure 2E)\n  criterion: Responses and per-ROI models as in M4. \"All sensorimotor and premotor areas\" is read\n    as the eight contralesional ROIs MOp, MOs-lateral, MOs-medial, SSp-ll, SSp-ul,\n    SSp-nosemouth, SSp-bfd and SSp-tr (Table S2). Table S1 lists a late Stroke against Rehab\n    difference at BH p < 0.05 for seven of them (all but MOs-medial_L). Reproduced when at least\n    six of the eight show a positive late Rehab - Stroke contrast at BH p < 0.05 (one fewer than\n    Table S1, the default 10% tolerance on a count of seven rounded up to one); partially\n    reproduced for three to five; not reproduced below three. The group difference maps are\n    shown.\n- id: fig2f-contralesional-m1-reward-rate\n  statement: Contralesional M1 activity changes correlated positively with the rate of rewarded\n    grasps early (Spearman r = 0.341) and late (r = 0.374) after stroke.\n  source: Results, Contralesional cortical activity is enhanced, paragraph 1; Figure 2F left\n  quote: >-\n    The enhanced cortical activity in the contralesional hemisphere was positively correlated to\n    the rate of successfully performed lever-pressing grasps (early: Spearman r=0.341, p=0.029;\n    late: Spearman r=0.374, p=0.003; Figure 2F left)\n  statistics:\n  - about: early\n    test: Spearman correlation\n    statistic: r = 0.341\n    p: 0.029\n    n: 101 sessions, 21 mice\n  - about: late\n    test: Spearman correlation\n    statistic: r = 0.374\n    p: 0.003\n  expected:\n  - quantity: Spearman r, contralesional M1 against reward rate, early\n    value: 0.341\n    tolerance: 0.034\n  - quantity: Spearman r, contralesional M1 against reward rate, late\n    value: 0.374\n    tolerance: 0.037\n  criterion: Correlation as in M6, ROI contralesional MOp, reward rate under both M2 readings.\n    Reproduced when, under one combination of the M2 and M6 readings, both correlations are\n    positive with p < 0.05 and r within tolerance; partially reproduced when both are positive\n    and significant with r out of tolerance, or only the late one holds.\n- id: fig2f-contralesional-m1-finger-bend\n  statement: Contralesional M1 activity changes correlated negatively with finger bending in the\n    late phase (Spearman r = -0.418).\n  source: Results, Contralesional cortical activity is enhanced, paragraph 1; Figure 2F right\n  quote: >-\n    but negatively correlated with fine motor outcome parameters such as finger bending in the\n    chronic stage after stroke (late, Spearman r=−0.418, p=0.001; Figure 2F right)\n  statistics:\n  - test: Spearman correlation\n    statistic: r = -0.418\n    p: 0.001\n  expected:\n    quantity: Spearman r, contralesional M1 against finger bend, late\n    value: -0.418\n    tolerance: 0.042\n  criterion: Per session, mean M4 response of contralesional MOp over rewarded grasps against the\n    session mean of finger bend minus the mouse's pre-stroke median (F2_SF4.ipynb, \"Supplementary\n    figure 4B\" cell, which uses dataset_finemotor_rel), Spearman, late sessions of all groups.\n    Reproduced when r is negative with p < 0.05 and within tolerance; partially reproduced when\n    negative and significant but out of tolerance.\n- id: figs2ab-ipsilesional-m1-transient\n  statement: Ipsilesional M1 activity was only transiently correlated with the success rate of\n    rewarded grasps and was not related to fine motor features.\n  source: Results, Contralesional cortical activity is enhanced, paragraph 1; Figure S2A and S2B\n  quote: Cortical activity in ipsilesional M1 was only transiently correlated with an improved\n    success rate of rewarded grasps, while there was no relation to fine motor features\n  criterion: As M6 and fig2f-contralesional-m1-finger-bend, ROI ipsilesional MOp. Reproduced when\n    the correlation with reward rate (either M2 reading, either M6 reading) has p < 0.05 and is\n    positive in exactly one of the two phases, and the correlation with finger bend has p >= 0.05\n    in both phases; partially reproduced when one of the two parts holds.\n- id: figs2c-lesion-volume-no-m1-effect\n  statement: Lesion volume had no clear influence on ipsilesional or contralesional M1 activity\n    early or late after stroke.\n  source: Results, Contralesional cortical activity is enhanced, paragraph 1; Figure S2C\n  quote: There was also no clear influence of stroke lesion volume on either ipsilateral or\n    contralateral M1 activity early or late after stroke\n  criterion: A claim of absence on the paper's test, Spearman correlation at p < 0.05, n = 16\n    stroke mice (Figure S2C legend). Per mouse and phase the mean of the M4 response of each M1\n    (F2_SF4.ipynb, \"Supplementary figure 4C - lesion size\") against lesion volume. Reproduced when\n    none of the four correlations has p < 0.05; all r reported.\n- id: figs3-matched-grasps\n  statement: The late contralesional activity increase in Rehab mice remained when only grasps\n    similar to the pre-stroke template, or only grasps with similar support-limb movements, were\n    included.\n  source: Results, Contralesional cortical activity is enhanced, paragraph 1; Figure S3B and S3D;\n    Table S1 rows \"S3B\" and \"S3D\"\n  quote: >-\n    when limiting the set of rewarded grasps by only including grasps with similar features\n    compared to their pre-stroke template (Supplementary Figure 3A), we still observed an increase\n    in contralesional activity for the Rehab group ... Likewise, restricting the set of rewarded\n    grasps including only grasps accompanied by similar support-limb movements also retained the\n    increase in contralesional activity for the Rehab group\n  criterion: Grasp selection as the Methods (Matched movements analysis) give it. For each\n    rewarded grasp, five feature time series (distance to the joystick, limb velocity, rotation,\n    aperture, bend) from -50 to 300 ms around onset at 150 Hz; per mouse the template is the mean\n    of its pre-stroke grasps; shape-based distance of each grasp to the template; a grasp is kept\n    when its distance is at or below the median distance of that mouse's pre-stroke grasps. The\n    same for the support-limb features over the task-limb grasp window. The code (SF5.ipynb)\n    computes the distance on the keypoint coordinate matrix in place of the five features (with\n    -7 to +45 frames); this is shown as a variant. Then M4 on each subset. Reproduced when, in\n    both subsets, contralesional MOp has a positive late Rehab - Stroke contrast at BH p < 0.05\n    (Table S1 gives p = 0.001 and 0.005); partially reproduced when one subset holds. Reported\n    kept-grasp counts are compared with 6073 and 6411.\n  depends_on:\n  - fig2d-contralesional-m1-late-rehab\n- id: fig3b-prestroke-model-contributions\n  statement: Before stroke the ridge model predicted grasp-aligned activity in both hemispheres;\n    task-limb movements dominated ipsilesional M1, while both task- and support-limb movements\n    contributed substantially to contralesional M1.\n  source: Results, Variance of neuronal activity explained, paragraph 1; Figure 3B\n  quote: >-\n    In particular, task-limb movements were the dominant contributors of activity within the\n    corresponding ipsilesional M1 region, whereas both task- and support-limb movements\n    contributed substantially to contralesional M1 activity (Figure 3B)\n  criterion: Model as M5, on pre-stroke sessions; for each partitioned prediction (task limb,\n    support limb, cue, reward) the mean over all pre-stroke rewarded grasps of the M1 trace over\n    the 1 s response window (F3_F4_SF6_SF7.ipynb, figure 3B, without the pre-stroke subtraction,\n    intercept excluded). \"Dominant\" and \"substantially\" are not defined by the paper; read here\n    as (a) in ipsilesional M1 the task-limb contribution is the largest of the four, and (b) in\n    contralesional M1 the support-limb contribution is positive and at least one third of the\n    task-limb contribution. Reproduced when both hold and the mean cross-validated R2 of the full\n    model in both M1 ROIs is above zero; partially reproduced when one holds.\n- id: fig3d-unique-variance-localized\n  statement: Unique explained variance of the support and task limbs localized to the\n    corresponding motor cortex, and that of the auditory cue to auditory cortex.\n  source: Results, Variance of neuronal activity explained, paragraph 1; Figure 3D\n  quote: >-\n    Spatial maps of uniquely explained variance (Figure 3D) further demonstrated that individual\n    behavioral variables such as the support and task limb could be very well located in the\n    respective motor cortex areas ... selectively accounted for activity within functionally\n    relevant cortical regions, including the auditory cortex\n  criterion: Unique explained variance maps as in M5, averaged over pre-stroke sessions in the\n    Allen-aligned, mirrored frame. Reproduced when the task-limb map, averaged within ROIs, is\n    highest in an ipsilesional MOp, MOs or SSp-ul ROI; the support-limb map is highest in the\n    corresponding contralesional ROIs; and the cue map is higher in the Allen auditory area (AUD)\n    than in any of the 28 Table S2 ROIs, where AUD lies inside the imaged field; partially\n    reproduced when two of the three hold.\n- id: figs4-full-model-contralesional-increase\n  statement: The full ridge model predictions reproduce the late increase of contralesional\n    activity in Rehab mice.\n  source: Results, Variance of neuronal activity explained, paragraph 1; Figure S4A; Table S1 rows\n    \"S4A\"\n  quote: Additionally, we show that our models correctly replicate the post-stroke increase of\n    contralesional activity, by plotting cortical response maps akin to figure 2E, but using the\n    full model predictions (Supplementary Figure 4A)\n  criterion: M4 applied to the full-model predictions of M5. Reproduced when contralesional MOp\n    has a positive late Rehab - Stroke contrast at BH p < 0.05 (Table S1 lists p < 0.001);\n    partially reproduced when positive but not significant.\n- id: fig4a-task-limb-prediction-ipsilesional-reduced\n  statement: Activity predicted by task-limb movements in ipsilesional M1 was reduced late after\n    stroke in both stroke groups (Stroke - Sham -0.139%, Rehab - Sham -0.145%).\n  source: Results, Increased contralesional activity reflects support limb representation,\n    paragraph 1; Figure 4A\n  quote: >-\n    Predicted activity in ipsilesional sensorimotor regions corresponding to the task limb was\n    reduced late after stroke (Ipsilesional M1, late; Stroke-Sham: −0.139%, 95%CI\n    [−0.237,−0.041], p=0.049; Rehab -Sham: −0.145%, 95%CI [−0.247,−0.043], p=0.049; linear mixed\n    models, Figure 4A)\n  statistics:\n  - about: Stroke - Sham, late, ipsilesional M1\n    test: linear mixed model, contrasts on estimated marginal means\n    p: 0.049\n    corrected: Benjamini-Hochberg\n    ci:\n      level: 0.95\n      low: -0.237\n      high: -0.041\n      unit: '% dF/F'\n    n: 8247 grasps, 21 mice\n  - about: Rehab - Sham, late, ipsilesional M1\n    test: linear mixed model, contrasts on estimated marginal means\n    p: 0.049\n    corrected: Benjamini-Hochberg\n    ci:\n      level: 0.95\n      low: -0.247\n      high: -0.043\n      unit: '% dF/F'\n  expected:\n  - quantity: Stroke - Sham task-limb predicted response, ipsilesional M1, late\n    value: -0.139\n    tolerance: 0.098\n    unit: '% dF/F'\n  - quantity: Rehab - Sham task-limb predicted response, ipsilesional M1, late\n    value: -0.145\n    tolerance: 0.102\n    unit: '% dF/F'\n  criterion: Task-limb partitioned predictions (M5) treated as in M4 (F3_F4_SF6_SF7.ipynb, figure\n    4 cells, response over 20 frames from onset). Reproduced when both late contrasts are\n    negative with BH p < 0.05 and within tolerance; partially reproduced when both are negative\n    and within tolerance but BH p is between 0.05 and 0.1 (the reported p sits at 0.049), or one\n    holds fully.\n- id: fig4a-task-limb-prediction-contralesional-unchanged\n  statement: Activity predicted by task-limb movements was not significantly increased in\n    contralesional M1 late after stroke.\n  source: Results, Increased contralesional activity reflects support limb representation,\n    paragraph 1; Figure 4A\n  quote: >-\n    and not significantly increased in the contralesional sensorimotor regions (Contralesional\n    M1, late; Stroke-Sham:0.001%, 95%CI [−0.070,0.067], p=0.99; Rehab - Stroke: 0.011%, 95%CI\n    [−0.061,0.083], p=0.99; linear mixed models, Figure 4A)\n  statistics:\n  - about: Stroke - Sham, late, contralesional M1\n    test: linear mixed model, contrasts on estimated marginal means\n    p: 0.99\n    corrected: Benjamini-Hochberg\n    ci:\n      level: 0.95\n      low: -0.070\n      high: 0.067\n      unit: '% dF/F'\n  - about: Rehab - Stroke, late, contralesional M1\n    test: linear mixed model, contrasts on estimated marginal means\n    p: 0.99\n    corrected: Benjamini-Hochberg\n    ci:\n      level: 0.95\n      low: -0.061\n      high: 0.083\n      unit: '% dF/F'\n  expected:\n  - quantity: Stroke - Sham task-limb predicted response, contralesional M1, late\n    value: 0.001\n    tolerance: 0.071\n    unit: '% dF/F'\n  - quantity: Rehab - Stroke task-limb predicted response, contralesional M1, late\n    value: 0.011\n    tolerance: 0.072\n    unit: '% dF/F'\n  criterion: A claim of absence on the paper's test, the M4 model on task-limb predictions with\n    BH correction at 0.05. Reproduced when no late group contrast in contralesional MOp is\n    significant; not reproduced when any is. Estimates and intervals reported either way.\n- id: fig4b-support-limb-prediction-contralesional\n  statement: The late increase in contralesional M1 activity, especially in Rehab mice, was\n    explained mainly by support-limb movements (a contrast of 0.075% that the text labels Rehab -\n    Sham).\n  source: Results, Increased contralesional activity reflects support limb representation,\n    paragraph 1; Figure 4B; Table S1 rows \"4B (top)\"\n  quote: >-\n    By contrast, increased contralesional cortical activity in the late phase - particularly in\n    animals receiving intensive motor training - was predominantly explained by movements of the\n    support limb (Contralesional M1, late; Rehab - Sham: 0.075%, 95%CI [0.035,0.116], p=0.013;\n    linear mixed models, Figure 4B)\n  statistics:\n  - about: late contralesional M1 contrast labelled Rehab - Sham in the text\n    test: linear mixed model, contrasts on estimated marginal means\n    p: 0.013\n    corrected: Benjamini-Hochberg\n    ci:\n      level: 0.95\n      low: 0.035\n      high: 0.116\n      unit: '% dF/F'\n  expected:\n    quantity: late support-limb predicted response contrast, contralesional M1\n    value: 0.075\n    tolerance: 0.041\n    unit: '% dF/F'\n  criterion: Support-limb partitioned predictions (M5) treated as in M4. The contrast has two\n    readings, (a) Rehab - Sham as printed, (b) Rehab - Stroke, as Table S1 lists \"(MOp_L) Late,\n    Stroke vs. Stroke + training\" at p = 0.013 and no Sham against Rehab row for MOp_L.\n    Reproduced when, under one reading, the late contrast is positive with BH p < 0.05 and within\n    tolerance; partially reproduced when positive and significant but out of tolerance.\n- id: fig4c-task-variables-not-significant\n  statement: Activity predicted by task variables (cue and reward) in contralesional M1 increased\n    late in Rehab mice, but not significantly (Rehab - Stroke 0.196%, p = 0.072).\n  source: Results, Increased contralesional activity reflects support limb representation,\n    paragraph 1; Figure 4C\n  quote: >-\n    Predicted activity maps associated with other task variables such as auditory cues or reward\n    processing, revealed an increase, albeit not significant, for mice receiving intensive\n    physical training (Contralesional M1, late; (Rehab - Stroke: 0.196%, 95%CI [0.067, 0.325],\n    p=0.072; linear mixed models, Figure 4C)\n  statistics:\n  - test: linear mixed model, contrasts on estimated marginal means\n    p: 0.072\n    corrected: Benjamini-Hochberg\n    ci:\n      level: 0.95\n      low: 0.067\n      high: 0.325\n      unit: '% dF/F'\n  expected:\n    quantity: Rehab - Stroke task-variable predicted response, contralesional M1, late\n    value: 0.196\n    tolerance: 0.129\n    unit: '% dF/F'\n  criterion: Cue plus reward partitioned predictions (M5) treated as in M4. A claim of absence on\n    the paper's test; reproduced when the late Rehab - Stroke contrast in contralesional MOp is\n    positive, within tolerance, and not significant after BH correction; not reproduced when it\n    is significant; partially reproduced when not significant but out of tolerance.\n- id: fig4e-support-limb-prediction-correlations\n  statement: Support-limb-driven contralesional activity correlated with late reward rate\n    (Spearman r = 0.360) and late accuracy (r = 0.561) across all groups.\n  source: Results, Increased contralesional activity reflects support limb representation,\n    paragraph 2; Figure 4E\n  quote: >-\n    Correlation analyses further identified that contralesional motor cortex activity was closely\n    related to support-limb performance metrics, including grasp success and accuracy for all\n    groups at late stages of the experiment (late reward rate: Spearman r=0.360, p=0.005; late\n    accuracy: Spearman r=0.561, p<0.001; Figure 4E)\n  statistics:\n  - about: late reward rate\n    test: Spearman correlation\n    statistic: r = 0.360\n    p: 0.005\n    n: 102 sessions, 21 mice\n  - about: late accuracy\n    test: Spearman correlation\n    statistic: r = 0.561\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: Spearman r, support-limb predicted contralesional M1 against reward rate, late\n    value: 0.360\n    tolerance: 0.036\n  - quantity: Spearman r, support-limb predicted contralesional M1 against accuracy, late\n    value: 0.561\n    tolerance: 0.056\n  criterion: M6 on the support-limb predicted response of contralesional MOp (M5), late sessions.\n    Reproduced when, under one combination of the M2 and M6 readings, both correlations are\n    positive with p < 0.05 and within tolerance; partially reproduced when both are positive and\n    significant with r out of tolerance, or one holds.\n- id: fig4d-task-limb-prediction-correlations\n  statement: Task-limb-driven contralesional activity correlated only weakly with task performance\n    (late reward rate r = -0.052, p = 0.695; late accuracy r = 0.264, p = 0.042).\n  source: Results, Increased contralesional activity reflects support limb representation,\n    paragraph 2; Figure 4D\n  quote: >-\n    Only weak correlations were observed between task-limb driven contralesional activity and task\n    performance metrics (reward rate at the late phase of the experiment: Spearman r=−0.052,\n    p=0.695; late accuracy: Spearman r=0.264, p=0.042; Figure 4D)\n  statistics:\n  - about: late reward rate\n    test: Spearman correlation\n    statistic: r = -0.052\n    p: 0.695\n  - about: late accuracy\n    test: Spearman correlation\n    statistic: r = 0.264\n    p: 0.042\n  expected:\n  - quantity: Spearman r, task-limb predicted contralesional M1 against reward rate, late\n    value: -0.052\n    tolerance: 0.1\n  - quantity: Spearman r, task-limb predicted contralesional M1 against accuracy, late\n    value: 0.264\n    tolerance: 0.026\n  criterion: M6 on the task-limb predicted response of contralesional MOp (M5), late sessions.\n    The tolerance for r = -0.052 is 0.1, as 10% of a value near zero is below the resolution of\n    a rank correlation over about 60 sessions. Reproduced when, under one combination of\n    readings, the reward-rate correlation has p >= 0.05 and the accuracy correlation is below\n    the support-limb one of fig4e and both r are within tolerance; partially reproduced when the\n    pattern holds with an r out of tolerance.\n  depends_on:\n  - fig4e-support-limb-prediction-correlations\n- id: fig4f-task-variable-prediction-correlations\n  statement: Task-variable-driven contralesional activity correlated with performance about as\n    weakly as task-limb-driven activity (late reward rate r = 0.202, p = 0.122; late accuracy r\n    = 0.285, p = 0.027).\n  source: Results, Increased contralesional activity reflects support limb representation,\n    paragraph 2; Figure 4F\n  quote: >-\n    comparable to those seen for unrelated behavioral variables (reward rate at the late phase of\n    the experiment: Spearman r=0.202, p=0.122; late accuracy: Spearman r=0.285, p=0.027; Figure\n    4F)\n  statistics:\n  - about: late reward rate\n    test: Spearman correlation\n    statistic: r = 0.202\n    p: 0.122\n  - about: late accuracy\n    test: Spearman correlation\n    statistic: r = 0.285\n    p: 0.027\n  expected:\n  - quantity: Spearman r, task-variable predicted contralesional M1 against reward rate, late\n    value: 0.202\n    tolerance: 0.02\n  - quantity: Spearman r, task-variable predicted contralesional M1 against accuracy, late\n    value: 0.285\n    tolerance: 0.029\n  criterion: M6 on the cue plus reward predicted response of contralesional MOp (M5), late\n    sessions. Reproduced when, under one combination of readings, the reward-rate correlation\n    has p >= 0.05, both r are within tolerance, and both are below the support-limb ones of\n    fig4e; partially reproduced when the pattern holds with an r out of tolerance.\n  depends_on:\n  - fig4e-support-limb-prediction-correlations\n- id: fig5b-transcallosal-fibers\n  statement: Rehab mice had the greatest increase in normalized BDA+ transcallosal fiber density,\n    above untreated stroke mice (0.1725 against 0.078).\n  source: Results, Intensive motor rehabilitation increases transcallosal and brainstem axonal\n    sprouting, paragraph 1; Figure 5B\n  quote: >-\n    Quantification of newly formed transcallosal projections from the contralesional to the\n    ipsilesional hemisphere revealed the greatest increase in fiber density in animals receiving\n    rehabilitative training compared with untreated stroke animals (normalized transcallosal\n    fibers: Rehab group, 0.1725 ± 0.0; Stroke group, 0.078 ± 0.0; Kruskal–Wallis test; Figure 5B)\n  expected:\n  - quantity: Rehab mean normalized transcallosal fibers\n    value: 0.1725\n    tolerance: 0.01725\n  - quantity: Stroke mean normalized transcallosal fibers\n    value: 0.078\n    tolerance: 0.0078\n  criterion: Per mouse, BDA+ fibers crossing the midline of the corpus callosum in every fourth\n    section, over BDA+ fibers in the brainstem corticospinal tract (Methods, Analysis of BDA+\n    transcallosal fibers); groups Sham 6, Stroke 7, Rehab 7 (Figure 5B legend). The printed SEMs\n    are 0.0, so tolerances are 10%. Whether the paper sums or averages over sections is not\n    stated; both are computed. Reproduced when the Rehab mean is the highest of the three\n    groups, the Kruskal-Wallis test across groups has p < 0.05, and both means are within\n    tolerance under one aggregation; partially reproduced when the ordering and test hold with a\n    mean out of tolerance.\n- id: fig5c-transcallosal-outcome-correlation\n  statement: Motor outcome of stroke mice at 28 days correlated positively with the number of BDA+\n    transcallosal fibers.\n  source: Results, Intensive motor rehabilitation increases transcallosal and brainstem axonal\n    sprouting, paragraph 1; Figure 5C\n  quote: Moreover, motor outcome across all stroke animals at 28 days post-stroke positively\n    correlated with the number of BDA⁺ transcallosal fibers connecting the two hemispheres\n    (Figure 5C)\n  criterion: Spearman correlation (Figure 5C legend) over Stroke and Rehab mice of normalized\n    transcallosal fibers against day 28 task performance. \"Motor outcome\" is not named; readings\n    are day 28 task performance (%), reward rate (both M2 readings) and accuracy. Reproduced when\n    the correlation is positive with p < 0.05 under one reading; partially reproduced when\n    positive but not significant under any.\n  depends_on:\n  - fig5b-transcallosal-fibers\n- id: figs5-overall-density-unchanged\n  statement: Overall normalized BDA+ fiber density in the basal ganglia and in the brainstem did\n    not differ between groups.\n  source: Results, Intensive motor rehabilitation increases transcallosal and brainstem axonal\n    sprouting, paragraph 2; Figure S5A-C\n  quote: While overall normalized fiber density within the basal ganglia and brainstem did not\n    differ significantly among groups (Supplementary Figure 5A-C; Kruskal–Wallis test)\n  criterion: A claim of absence on the paper's test, Kruskal-Wallis across Sham, Stroke and Rehab\n    at p < 0.05 (Figure S5 legend), on per-mouse normalized counts in the ipsilesional basal\n    ganglia and on total brainstem density. Reproduced when neither test has p < 0.05.\n- id: fig5e-ipsilesional-ventral-sprouting\n  statement: Labeled fibers in Sham mice targeted mainly contralesional brainstem nuclei; Stroke\n    mice had fewer fibers with sparse ipsilesional projections; Rehab mice showed pronounced\n    sprouting into ventral ipsilesional nuclei.\n  source: Results, Intensive motor rehabilitation increases transcallosal and brainstem axonal\n    sprouting, paragraph 2; Figure 5E\n  quote: >-\n    In sham animals, labeled fibers predominantly targeted contralesional brainstem nuclei. In\n    stroke animals without training, overall fiber counts were reduced, but included sparse\n    projections to ipsilesional brainstem regions. By contrast, animals undergoing intensive\n    rehabilitation exhibited pronounced sprouting into ventrally located ipsilesional nuclei\n  criterion: Heatmaps as figure_5.ipynb builds them (300 um grid, coordinates mirrored for mice\n    with a left stroke, normalized by the mouse's CST count, averaged over its three sections,\n    then over the group). Per group, the ipsilesional fraction of total normalized brainstem\n    fibers, and the ipsilesional fraction in the ventral half of the section. Reproduced when\n    Sham has an ipsilesional fraction below 0.5, Stroke has a lower total than Sham, and Rehab\n    has the highest ventral ipsilesional density of the three groups; partially reproduced when\n    two of the three hold. These summaries are fixed here; the paper shows only the maps.\n- id: fig5-contralesional-nuclei-not-increased\n  statement: Most contralesional brainstem targets showed reduced or unchanged BDA+ fiber density\n    in the stroke groups relative to Sham.\n  source: Results, Intensive motor rehabilitation increases transcallosal and brainstem axonal\n    sprouting, paragraph 3; Figures 5F-K, O, P\n  quote: >-\n    most contralesional targets—including the nucleus cuneiformis, periaqueductal grey, midbrain\n    and pontine reticular nuclei, pedunculopontine nucleus, ventral tegmental area, and superior\n    central nucleus raphe—displayed either reduced or unchanged BDA⁺ fiber density in stroke\n    groups relative to sham controls (Figures 5F–K, O, P; Kruskal–Wallis test)\n  criterion: Per-nucleus normalized counts (Methods, Analysis of BDA+ fibers in the brainstem)\n    on the contralesional side for CUN, PAG, MRN, PRNr, PPN, VTN and CS, Kruskal-Wallis at p <\n    0.05 (Figure 5 legend). Reproduced when, for at least six of the seven, neither stroke group\n    mean exceeds the Sham mean with a significant test; not reproduced when three or more show a\n    significant increase.\n- id: fig5h-ipsilesional-mrn\n  statement: Rehab mice had markedly more fibers in the ipsilesional midbrain reticular nucleus\n    (0.63) than Stroke (0.08) or Sham (0.09) mice.\n  source: Results, Intensive motor rehabilitation increases transcallosal and brainstem axonal\n    sprouting, paragraph 3; Figure 5H\n  quote: >-\n    we observed a marked enhancement of fibers targeting the ipsilesional midbrain reticular\n    nucleus (Rehab group, 0.63 ± 0.0; Stroke group, 0.08 ± 0.0; Sham group, 0.09 ± 0.0;\n    Kruskal–Wallis test; Figure 5H)\n  expected:\n  - quantity: Rehab mean normalized fibers, ipsilesional MRN\n    value: 0.63\n    tolerance: 0.063\n  - quantity: Stroke mean normalized fibers, ipsilesional MRN\n    value: 0.08\n    tolerance: 0.008\n  - quantity: Sham mean normalized fibers, ipsilesional MRN\n    value: 0.09\n    tolerance: 0.009\n  criterion: Per mouse, normalized ipsilesional MRN fibers over its three brainstem sections\n    (Methods). The paper does not say whether section counts are summed or averaged; both are\n    computed (figure_5.ipynb averages sections for the heatmaps). Printed SEMs are 0.0, so\n    tolerances are 10%. Reproduced when Rehab is highest, Kruskal-Wallis across groups has p <\n    0.05, and the means are within tolerance under one aggregation; partially reproduced when\n    the ordering and test hold.\n- id: fig5o-ipsilesional-prnr\n  statement: Rehab mice had more fibers in the ipsilesional pontine reticular nucleus (1.21) than\n    Stroke mice (0.36).\n  source: Results, Intensive motor rehabilitation increases transcallosal and brainstem axonal\n    sprouting, paragraph 3; Figure 5O\n  quote: >-\n    and the ipsilesional pontine reticular nucleus (Rehab group, 1.21 ± 0.0; Stroke group, 0.36 ±\n    0.0; Kruskal–Wallis test; Figure 5O)\n  expected:\n  - quantity: Rehab mean normalized fibers, ipsilesional PRNr\n    value: 1.21\n    tolerance: 0.121\n  - quantity: Stroke mean normalized fibers, ipsilesional PRNr\n    value: 0.36\n    tolerance: 0.036\n  criterion: As fig5h-ipsilesional-mrn, for the ipsilesional PRNr. Reproduced when Rehab exceeds\n    Stroke, Kruskal-Wallis has p < 0.05, and the means are within tolerance under one\n    aggregation; partially reproduced when the ordering and test hold.\n- id: fig5r-locomotion-nuclei\n  statement: Across locomotion-related nuclei, ipsilesional fiber density was consistently higher\n    in Rehab than in Stroke mice.\n  source: Results, Intensive motor rehabilitation increases transcallosal and brainstem axonal\n    sprouting, paragraph 4; Figure 5R\n  quote: >-\n    When considering all locomotion-related nuclei (nucleus cuneiformis, pedunculopontine nucleus,\n    pontine and midbrain reticular nuclei, middle cerebellar peduncle, and tegmental reticular\n    nucleus), ipsilesional fiber density was consistently elevated in the Rehab group compared to\n    the untreated stroke animals (Figure 5R)\n  criterion: The legend names the panel a statistical analysis without naming the test; the\n    Figure 5 legend's test for nuclei is Kruskal-Wallis at p < 0.05, which is used. Readings for\n    what is tested, (a) per-mouse sum of normalized ipsilesional fibers over CUN, PPN, PRNr,\n    MRN, mcp and TRN, Rehab against Stroke; (b) each of the six nuclei separately. Reproduced\n    when (a) is significant with Rehab higher, or Rehab is higher in all six with at least four\n    significant; partially reproduced when Rehab is higher in at least five of six.\n- id: fig5stu-ipsilesional-nuclei-outcome\n  statement: Sprouting into the ipsilesional midbrain reticular nucleus, nucleus cuneiformis and\n    pontine reticular nucleus correlated positively with accuracy and task success at 28 days,\n    while fiber density in the corresponding contralesional nuclei was uncorrelated or negatively\n    correlated.\n  source: Results, Intensive motor rehabilitation increases transcallosal and brainstem axonal\n    sprouting, paragraph 4; Figures 5S-U\n  quote: >-\n    Correlating fiber density with behavioral performance at 28 days post-stroke revealed that\n    axonal sprouting into the ipsilesional midbrain reticular nucleus, nucleus cuneiformis, and\n    pontine reticular nucleus positively correlated with task accuracy and success in the\n    lever-pressing assay (Figures 5S-U; Spearman correlation). In contrast, fiber density in the\n    corresponding contralesional nuclei was uncorrelated or negatively correlated with motor\n    outcomes\n  criterion: Spearman correlation over mice with day 28 behavior. Per the legend, MRN against\n    accuracy (5S), CUN and PRNr against task performance (5T, 5U); task performance is read as\n    (a) % rewarded trials, (b) reward rate under both M2 readings. Which mice enter is not stated\n    beyond \"28 days after stroke\"; readings are all mice with tracing and day 28 behavior, and\n    stroke mice only. Reproduced when, under one reading, all three ipsilesional correlations are\n    positive with p < 0.05 and no contralesional one is positive with p < 0.05; partially\n    reproduced when two of three ipsilesional correlations hold.\n- id: fig6bc-hemicord-no-difference\n  statement: Normalized BDA+ fiber counts in the stroke-denervated hemicord and the number of\n    midline-crossing fibers did not differ among groups.\n  source: Results, Intensive motor rehabilitation prevents unspecific axonal sprouting in the\n    spinal cord, paragraph 1; Figure 6B and 6C\n  quote: >-\n    Quantification of normalized BDA⁺ fiber counts within the stroke-denervated hemicord revealed\n    no significant differences among groups (Sham, Stroke, and Rehab group; Kruskal–Wallis test;\n    Figure 6B), nor in the number of midline-crossing fibers (Figure 6C)\n  criterion: A claim of absence on the paper's test, Kruskal-Wallis across Sham (6), Stroke (9)\n    and Rehab (7) at p < 0.05 (Figure 6 legend), on per-mouse normalized hemicord counts and on\n    normalized midline-crossing counts. Reproduced when neither test has p < 0.05.\n- id: fig6d-c2-stroke-sprouting\n  statement: In untreated stroke mice BDA+ fiber density was increased in cervical segment C2\n    (Stroke 0.77, Sham 0.23, Rehab 0.14).\n  source: Results, Intensive motor rehabilitation prevents unspecific axonal sprouting in the\n    spinal cord, paragraph 1; Figure 6D\n  quote: >-\n    In untreated stroke animals, BDA⁺ fiber density was increased in the proximal cervical segment\n    C2 (Stroke, 0.77 ± 0.37; Sham, 0.23 ± 0.03; Rehab, 0.14 ± 0.02; two-way ANOVA with Bonferroni\n    post hoc; Figure 6D)\n  expected:\n  - quantity: Stroke mean normalized fibers, C2\n    value: 0.77\n    tolerance: 0.37\n  - quantity: Sham mean normalized fibers, C2\n    value: 0.23\n    tolerance: 0.03\n  - quantity: Rehab mean normalized fibers, C2\n    value: 0.14\n    tolerance: 0.02\n  criterion: Per-mouse normalized fibers per cervical segment of the denervated hemicord (Methods,\n    Analysis of midline-crossing BDA+ fibers); a two-way ANOVA of group by segment (C1 to C8)\n    with Bonferroni post hoc tests between groups within segment. Tolerances are the printed\n    SEMs. Reproduced when at C2 Stroke is above both other groups with a Bonferroni-corrected p\n    < 0.05 against at least one, and the three means are within tolerance; partially reproduced\n    when the ordering holds without significance.\n- id: fig6d-c8-rehab-sprouting\n  statement: Rehab mice showed pronounced BDA+ fiber sprouting in distal cervical segment C8\n    (Rehab 0.79, Stroke 0.24, Sham 0.09).\n  source: Results, Intensive motor rehabilitation prevents unspecific axonal sprouting in the\n    spinal cord, paragraph 1; Figure 6D\n  quote: >-\n    In contrast, animals receiving intensive rehabilitative training displayed pronounced BDA⁺\n    fiber sprouting in the distal cervical segment C8 (Rehab, 0.79 ± 0.38; Stroke, 0.24 ± 0.09;\n    Sham, 0.09 ± 0.01; Figure 6D)\n  expected:\n  - quantity: Rehab mean normalized fibers, C8\n    value: 0.79\n    tolerance: 0.38\n  - quantity: Stroke mean normalized fibers, C8\n    value: 0.24\n    tolerance: 0.09\n  - quantity: Sham mean normalized fibers, C8\n    value: 0.09\n    tolerance: 0.01\n  criterion: As fig6d-c2-stroke-sprouting, at C8 with Rehab highest. Reproduced when Rehab is\n    above both groups with a Bonferroni-corrected p < 0.05 against at least one and the means are\n    within tolerance; partially reproduced when the ordering holds without significance.\n- id: fig6e-segment-sprouting-uncorrelated\n  statement: Neither C2 nor C8 fiber density correlated with task performance 28 days after\n    stroke.\n  source: Results, Intensive motor rehabilitation prevents unspecific axonal sprouting in the\n    spinal cord, paragraph 2; Figure 6E\n  quote: Neither fiber density in segment C2 nor C8 was correlated with task performance in the\n    lever-pressing assay (Pearson’s correlation; Figure 6E)\n  criterion: A claim of absence on the paper's test, Pearson correlation at p < 0.05 of\n    normalized C2 and C8 fibers against day 28 task performance (Figure 6E legend), read as %\n    rewarded trials with reward rate (both M2 readings) as a variant. Reproduced when neither\n    correlation has p < 0.05 for task performance in %.\n- id: fig6gh-laminar-sprouting\n  statement: In untreated stroke mice sprouting was prominent in laminae IV-V and VI-VII, while\n    neither stroke group showed enhanced targeting of lamina IX motor neuron pools.\n  source: Results, Intensive motor rehabilitation prevents unspecific axonal sprouting in the\n    spinal cord, paragraph 2; Figure 6G and 6H\n  quote: >-\n    In untreated stroke animals, sprouting was prominent within laminae IV–V, corresponding to\n    proprioceptive regions, and laminae VI–VII, associated with sympathetic control (Figure 6H).\n    In contrast, neither stroke group exhibited enhanced targeting of motor neuron pools in lamina\n    IX (Fig. 6G, H)\n  criterion: Per-mouse normalized fibers per lamina group (1-3, 4-5, 6-7, 8-9; Methods) in the\n    proximal (C1-C4) and distal (C5-C8) denervated hemicord; two-way ANOVA of group by lamina\n    with Bonferroni post hoc (Figure 6 legend). The paper's template merges laminae 8 and 9, so\n    lamina IX is read as the 8-9 group. Reproduced when, in the distal cord, Stroke is above\n    Sham with corrected p < 0.05 in laminae 4-5 or 6-7, and neither stroke group is above Sham\n    with corrected p < 0.05 in laminae 8-9 at either level; partially reproduced when Stroke is\n    highest in 4-5 and 6-7 without significance and the 8-9 part holds.\n- id: fig6i-no-boundary-sprouting\n  statement: Excessive sprouting at the gray-white matter boundaries of the dorsolateral,\n    ventrolateral or ventromedial funiculi was not seen in any group.\n  source: Results, Intensive motor rehabilitation prevents unspecific axonal sprouting in the\n    spinal cord, paragraph 2; Figure 6I\n  quote: Excessive sprouting at gray– white matter boundaries within the dorsolateral,\n    ventrolateral, or ventromedial funiculi was not observed in any group (Figure 6I)\n  criterion: A claim of absence on the paper's test, two-way ANOVA of group by boundary (A, B, C)\n    with Bonferroni post hoc at p < 0.05 (Figure 6 legend), on normalized fibers crossing into\n    the white matter. Reproduced when no group differs from Sham at any boundary.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/panzeri-2025.yaml paper/10.1101-2025.11.24.690099.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Checker passes. Now the style checks: em dashes, "rather", and colon-space in plain scalars.

**Agent calls Bash**

```bash
cd  grep -n "—\|rather" claims/panzeri-2025.yaml; python - <<'EOF'
import yaml
from yaml import ScalarNode
txt=open('claims/panzeri-2025.yaml').read()
node=yaml.compose(txt)
def walk(n):
    if isinstance(n, ScalarNode):
        if n.style is None and ': ' in n.value: print('PLAIN COLON', n.start_mark.line+1, n.value[:60])
    elif hasattr(n,'value'):
        for v in n.value:
            if isinstance(v, tuple): walk(v[0]); walk(v[1])
            else: walk(v)
walk(node)
EOF
```

```
1089:    most contralesional targets—including the nucleus cuneiformis, periaqueductal grey, midbrain
1091:    central nucleus raphe—displayed either reduced or unchanged BDA⁺ fiber density in stroke
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/panzeri-2025.yaml",
 "old_string": "    most contralesional targets—including the nucleus cuneiformis, periaqueductal grey, midbrain\n    and pontine reticular nuclei, pedunculopontine nucleus, ventral tegmental area, and superior\n    central nucleus raphe—displayed either reduced or unchanged BDA⁺ fiber density in stroke\n    groups relative to sham controls (Figures 5F–K, O, P; Kruskal–Wallis test)",
 "new_string": "    Detailed quantification across individual nuclei (Figure 5D) showed that most contralesional\n    targets ... displayed either reduced or unchanged BDA⁺ fiber density in stroke groups relative\n    to sham controls (Figures 5F–K, O, P; Kruskal–Wallis test)"
}
```

```
The file claims/panzeri-2025.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/panzeri-2025.yaml paper/10.1101-2025.11.24.690099.txt; grep -c "—\|rather" claims/panzeri-2025.yaml; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python -c "
import yaml;c=yaml.safe_load(open('claims/panzeri-2025.yaml'))['claims']
print(len(c), sum('quote' in x for x in c), sum('statistics' in x for x in c), sum('criterion' in x for x in c), sum('expected' in x for x in c))"
```

```
45 45 21 45 26
```

**Agent**

I've written `claims/panzeri-2025.yaml` with 45 claims. The quote checker passes with 0 problems (all 45 quotes, 86 statistical values found in the text). Nothing is committed.

**What I read**
- **Paper:** the bioRxiv preprint doi:10.1101/2025.11.24.690099 (posted 26 Nov 2025), full text from the HTML: Results, figure legends, Discussion and Methods.
- **Supplement:** `supp-media-1.pdf` (Tables S1 and S2, legends for Figures S1 to S5).
- **Code:** github.com/Wahl-lab/Panzeri_ContralesionalStroke at commit `1b598239495f3696f8d0725e50c3c82e24610eb0`. It holds the DataJoint preprocessing, the ridge model code and the figure notebooks.

**Claims**
- All 45 have quotes; none needed `inferred`.
- 21 have statistics, 26 have expected values, and all 45 have criteria.
- They cover Figures 1 to 6 and S1 to S5. All are `data: dataset`; whether the dataset holds the MRI, histology and pose estimates is for the author to find.

**Details the paper leaves open, with the readings named**
- **Reward rate:** the Methods give % rewarded trials divided by session seconds; the code counts rewarded grasps divided by the end time of the last trial.
- **Figure 1F to 1H models:** the R formula is an image missing from the text, and the code for these panels is not in the repository. For per-grasp features I used the code's support-limb form, `y ~ p*g + (1|mouse_id/d)` with Bonferroni within each phase. For per-session measures that day term cannot be fitted, so the readings are `(1|mouse_id)` on raw values with the pre-stroke phase included, or on values relative to the pre-stroke baseline. The code's no-interaction model is a variant.
- **Activity and behaviour correlations (Fig 2F, 4D to 4F):** behaviour taken raw, as the code does, or relative to the pre-stroke baseline, as the Fig 2F legend says.
- **Fig 1I outcome:** reward rate, as the text and legend say, or % performance restricted to sessions above 5%, as the code does.
- **Contrast labels that disagree with Table S1:** in Fig 1H finger bend, Fig 2D late ipsilesional M1 and Fig 4B, the main text and Table S1 name different group pairs for the same p-value. Both pairs are readings.
- **Table S1 row labels:** they are shifted by one panel letter from the figures, so I matched rows by order and content. That is how the Fig 1H rotation effect was placed in the late phase.
- **Fig 1F late Rehab minus Stroke:** the printed interval [0.012, 0.017] does not contain the estimate 0.031. I treated it as a misprint and set the tolerance from the lower bound. Table S1 also gives p < 0.001 for late Sham vs Rehab, where the main text gives p = 1.
- **Matched-movement analysis:** the Methods use five feature time series; the code uses keypoint coordinates. The Methods are followed and the code is a variant.
- **Grasp features:** the Methods name DeepLabCut; the Fig 1 code reads a SLEAP-based table.
- **Vague terms:** "dominant" and "substantially" (Fig 3B), "all sensorimotor and premotor areas" (Fig 2E) and "motor outcome" (Fig 5C) have no definition in the paper. The thresholds and readings I fixed for them are marked as my own in the criteria.
- **Histology:** whether counts are summed or averaged over sections is not stated, so both are computed. The printed SEMs of "± 0.0" mean those claims use the default 10% tolerance.
- **Mouse selection:** the code restricts Figures 2 to 4 to database mouse IDs above 40. The paper's 21 mice are used.

**Missing from the paper**
- The Methods equations and the R model formula are images that the text does not include, and the main-text PDF is not under `paper/`.
- The code has no cells for the Fig 1F to 1H group comparisons, nor for the Kruskal-Wallis, ANOVA and correlation tests of Figures 5 and 6.
- No test statistics are reported for the histology results, and Figures 5C, 5R and 5S to 5U give no correlation values in the text.

## End of run

36 turns, 8 minutes, $3.40 at API prices, result: success.
