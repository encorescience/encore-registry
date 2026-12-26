# balakrishnan-2025 · claims · run 51741308582

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls; ls -la paper claims tools; wc paper/*.txt; grep -n '^#' docs/protocol.md; cat claims/fouke-2025.yaml
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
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
[... 800 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; cat papers/datasets/balakrishnan-2025.yaml; cat claims/fouke-2025.yaml | head -c 24000; ls schemas; ls claims | grep balak
```

**Agent calls Bash**

```bash
cat tools/claims_check.py | head -150; cat schemas/claim*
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

[... 446 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,420p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 421,900p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 901,1150p paper/*.txt; grep -n -i 'github\|zenodo\|dandi' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2025.09.053.txt",
 "offset": 10,
 "limit": 140
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2025.09.053.txt",
 "offset": 150,
 "limit": 160
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2025.09.053.txt",
 "offset": 310,
 "limit": 115
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1150,1524p paper/*.txt | awk 'length>25'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code; cd $TMPDIR/code; for r in haesemeyer/thermonavi_behavior kaarthik-balakrishnan/thermonavigation-simulation haesemeyer/thermonavi_stan haesemeyer/thermonavi_imaging; do git clone -q https://github.com/$r; (cd $(basename $r); echo $r; git log -1 --format='%H %cd'; git ls-files | grep -v -E 'png|pdf' | head -60 | xargs -d '\n' wc -l); done; echo $TMPDIR
```

```
haesemeyer/thermonavi_behavior
c9aa629877e82f41eb9e9359ead8862aeba0a2af Thu Aug 14 16:26:26 2025 -0400
    21 .gitignore
    20 LICENSE
   241 constant_temp_analysis.py
    19 environment.yml
   413 gradient_analysis.py
   746 kinematics_compare.py
    84 loading.py
   139 plot_funs.py
   276 pre_processing.py
   409 simulation_compare.py
   384 utils.py
  2752 total
kaarthik-balakrishnan/thermonavigation-simulation
a0000075c06fb5e47278588a6f6239fea97d3e4e Wed Jun 18 15:04:14 2025 -0400
  217 Compare_KLdivergence.py
   20 LICENSE.txt
  269 ModelSimulations.py
  188 ModelSimulations_fromExperiment.py
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/Table S1/{f=1} f' paper/*.txt; grep -n 'Table S1' paper/*.txt; sed -n 1420,1524p paper/*.txt | head -120; which pdftoppm pdftotext
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/thermonavi_behavior/kinematics_compare.py"
}
```

```
1	"""
2	Script for additional analysis of swim kinematics and comparison between gradient and constant temperature experiments
3	"""
4	
5	import matplotlib as mpl
6	import matplotlib.pyplot as pl
7	import argparse
8	import os
9	from os import path
10	import numpy as np
11	import pandas as pd
12	import utils
13	from typing import Dict, List, Optional
14	from gradient_analysis import align_thresh, max_reversal_length
15	import scipy.stats as sts
16	from plot_funs import set_journal_style, remove_spines, format_legend
17	
18	
19	def bootstrap_nan_data(data: np.ndarray, n_boot: int, bootfun) -> np.ndarray:
20	    """
[... 727 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/thermonavi_behavior/gradient_analysis.py"
}
```

```
1	"""
2	Analysis script for KAB gradient experiments
3	To be run in context of behavioral_fever repo
4	"""
5	
6	import matplotlib as mpl
7	import matplotlib.pyplot as pl
8	import argparse
9	import os
10	from os import path
11	from typing import Any, List, Tuple
12	import numpy as np
13	import pandas as pd
14	import loading
15	import pre_processing as preproc
16	import seaborn as sns
17	import plot_funs as pf
18	import utils
19	from utils import occupancy
20	from plot_funs import set_journal_style, remove_spines
[... 394 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/code/thermonavi_behavior; cat pre_processing.py loading.py
```

```
"""
Routines for experimental data processing to call swim bouts etc.
"""

import numpy as np
import pandas as pd
from scipy.ndimage import gaussian_filter1d
from scipy.signal import find_peaks
from typing import Tuple


def average_angle(angles: np.ndarray) -> np.ndarray:
    """
    Computes an average angle through decomposition
    :param angles: The individual angles to average in radians
    :return: The average angle
    """
    x, y = np.cos(angles), np.sin(angles)
    return np.arctan2(np.mean(y), np.mean(x))

[... 342 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/code/thermonavi_behavior; cat utils.py; sed -n 1,241p constant_temp_analysis.py
```

```
"""
Utility functions
"""
import numpy as np
from dataclasses import dataclass
import pandas as pd
from typing import List
from os import path
import os


@dataclass
class ChamberEstimate:
    """Class for storing the estimated boundaries of the behavior chamber"""
    x_min: float
    x_max: float
    y_min: float
    y_max: float


[... 607 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n 'Table S1\|=== page' paper/*.txt | tail -8; tail -110 paper/*.txt | paste -sd'|' ; which pdftoppm; python -c "import fitz" ; cat papers/datasets/README* 2>/dev/null | head -5; ls -d entries/balak* attempts/balak* 2>/dev/null; ls papers | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd /tmp/claude-1001/code/thermonavi_imaging; sed -n 1,330p cluster_HtColdFlow_S2P_hindbrain.py
```

```
"""
Script to cluster hot-cold flow experiment temperature responses and model how these responses could encode
delta-deviation.
"""

import numpy as np
import matplotlib.pyplot as pl
import h5py
import matplotlib as mpl
import argparse
import os
from os import path
from sklearn.linear_model import RidgeCV, LinearRegression, LogisticRegressionCV
import seaborn as sns
import scipy.stats as sts
import mine
import utilities
from scipy.ndimage import gaussian_filter1d
import pandas as pd
import model
[... 311 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/code/thermonavi_imaging; sed -n 330,900p cluster_HtColdFlow_S2P_hindbrain.py
```

```
sns.heatmap(df_cluster_corrs, vmin=-1, vmax=1, center=0)
    fig.savefig(path.join(hdf_dir, "REVISION_S3D_Pairwise_Cluster_Correlations.pdf"))

    # distribution of pairwise activity correlations in unclustered group
    pw_unclust_corr = np.corrcoef(all_temperature_neurons[cluster_membership==-1])
    pw_uc_unique = pw_unclust_corr[np.triu_indices(pw_unclust_corr.shape[0], 1)].ravel()
    fig = pl.figure()
    max_count = pl.hist(pw_uc_unique, 250, density=True)[0].max()
    pl.plot([np.sqrt(0.5), np.sqrt(0.5)], [0, max_count], 'k--')
    pl.xlim(-1, 1)
    pl.xticks([-1.0, -0.5, 0.0, 0.5, 1.0])
    pl.xlabel("Pairwise correlation")
    pl.ylabel("Density")
    sns.despine()
    fig.savefig(path.join(hdf_dir, "REVISION_S3C_pairwise_act_corr_unclustered.pdf"))


    # combined activity plots
    fig = pl.figure()
    pl.fill_between(time, cluster_avgs[0] - cluster_errs[0], cluster_avgs[0] + cluster_errs[0], alpha=0.3, color='C1')
[... 552 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/code/thermonavi_imaging; cat collect_HtCldFlow_S2P_TempRes.py cluster_HtColdFlow_S2P_trigeminal.py
```

```
"""
Script to fit MINE on Suite2P segmented imaging data from Kaarthik's flow setup
"""

import argparse
import os
from os import path
import numpy as np
import h5py
from tifffile import imread
from rwave_data_fit import interpolate_rows
import mine
import re
from utilities import safe_standardize
from typing import Tuple
from scipy.ndimage import gaussian_filter1d


def get_frame_duration(file_name: str) -> float:
    info_file = open(file_name, 'rt')
[... 370 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/code/thermonavi_imaging; cat nonlin_HtColdFlow_S2P_hindbrain.py; sed -n 30,336p spatial_HtColdFlow_S2P_hindbrain.py
```

```
import numpy as np
import matplotlib.pyplot as pl
import h5py
import matplotlib as mpl
import argparse
import os
from os import path
from model import get_standard_model
import utilities
from taylorDecomp import complexity_scores, d2ca_dr2
import seaborn as sns
from cluster_HtColdFlow_S2P_hindbrain import set_journal_style


if __name__ == '__main__':
    set_journal_style(23, 23)
    mpl.rcParams['pdf.fonttype'] = 42
    os.environ["CUDA_VISIBLE_DEVICES"] = "-1"

    a_parser = argparse.ArgumentParser(prog="spatial_HtColdFlow_S2P_hindbrain",
[... 411 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/code; cat thermonavi_behavior/simulation_compare.py | sed -n 1,330p; cat thermonavigation-simulation/Compare_KLdivergence.py
```

```
"""
Script for behavioral analysis in 3rd order Markov Model simulations
"""


import pickle
import numpy as np
import plot_funs as pf
from os import path
import os
import matplotlib.pyplot as pl
import matplotlib as mpl
import pandas as pd
import utils
from kinematics_compare import turn_cut, plot_corr_straps
from typing import List, Tuple, Optional, Union
import seaborn as sns
import argparse
import scipy.stats as sts

[... 525 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/code; cat thermonavi_stan/swim_mode_ll_test_prefit.py thermonavigation-simulation/PaperFigures.py; sed -n 1,120p thermonavi_stan/utilities.py
```

```
<persisted-output>
Output too large (30.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/590a9d08-d766-483e-9f7d-1881be2c7710/tool-results/byl6echbe.txt

Preview (first 2KB):
"""
Script for plots related to transition model characterization
"""

import cmdstanpy as stan
import numpy as np
import matplotlib.pyplot as pl
from os import path
import seaborn as sns
import pandas as pd
import argparse
import utilities as util
import os
import h5py
import scipy.stats as sts
from emission_ll_test_prefit import set_journal_style
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/code; sed -n 40,309p thermonavi_stan/swim_mode_ll_test_prefit.py
```

```
train_temp = np.hstack([np.array(tj["Temperature"]) for tj in train_traj])
    train_dtemp = np.hstack([np.array(tj["Prev Delta T"]) for tj in train_traj])
    train_activity = []
    for tj in train_traj:
        train_activity.append(np.hstack([np.array(tj[f"Cluster activity_{cix}"])[:, None] for cix in range(n_activity)]))
    train_activity = np.vstack(train_activity)
    train_activity[np.isnan(train_activity)] = 0
    train_traj_len = np.hstack([tj.shape[0] for tj in train_traj])

    # test data
    test_modes = np.hstack([np.array(tj["State"]) for tj in test_traj]).astype(int)
    test_temp = np.hstack([np.array(tj["Temperature"]) for tj in test_traj])
    test_dtemp = np.hstack([np.array(tj["Prev Delta T"]) for tj in test_traj])
    test_activity = []
    for tj in test_traj:
        test_activity.append(
            np.hstack([np.array(tj[f"Cluster activity_{cix}"])[:, None] for cix in range(n_activity)]))
    test_activity = np.vstack(test_activity)
    test_activity[np.isnan(test_activity)] = 0
    test_traj_len = np.hstack([tj.shape[0] for tj in test_traj])
[... 251 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/code; sed -n 1,120p thermonavi_stan/utilities.py; sed -n 330,409p thermonavi_behavior/simulation_compare.py; grep -n -A45 'def lineplot' thermonavi_behavior/plot_funs.py; cat thermonavi_stan/models/swim_mode_MM_stim.stan; sed -n 60,143p thermonavi_stan/swim_mode_MM.py
```

```
# Utility functions
import pandas as pd
import numpy as np
from typing import List, Tuple, Any
from os import path
import os
import argparse


class CheckArgs(argparse.Action):
    """
    Check our command line arguments for validity
    """
    def __init__(self, option_strings, dest, nargs=None, **kwargs):
        if nargs is not None:
            raise ValueError("nargs not allowed")
        super().__init__(option_strings, dest, **kwargs)

    def __call__(self, parser, namespace, values: Any, option_string=None):
        if self.dest == 'folder':
[... 455 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/code; grep -n -A60 'def greedy_corr_cluster' thermonavi_imaging/utilities.py; sed -n 60,250p thermonavi_imaging/mine.py; sed -n 60,364p thermonavi_stan/emission_ll_test_prefit.py | head -150; sed -n '/Table S1/=' /dev/null; sed -n 1393,1420p paper/*.txt | paste -sd'|'
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2025.09.053.supp.pdf",
 "pages": "2,4,6,8,10,12,14"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The PDF tool has no renderer here, so I'll use a Python one in a temporary directory to view the supplement figures (KL labels in S1G/H, for example, are ambiguous in the text).

**Agent calls Bash**

```bash
cd /tmp/claude-1001 && python -m venv v >/dev/null && v/bin/pip -q install pypdfium2 pillow 2>&1 | tail -2; mkdir -p img scr; cat > scr/r.py <<'E'
import pypdfium2 as p,sys
d=p.PdfDocument(sys.argv[1])
for i in (1,3,5,7,9,11,13): d[i].render(scale=1.8).to_pil().save(f"/tmp/claude-1001/img/p{i+1}.png")
E
v/bin/python -I scr/r.py paper/*.pdf; ls img
```

**Agent calls Bash**

```bash
cd  for i in 000697 000707 000708 001337 001339; do curl -s https://api.dandiarchive.org/api/dandisets/$i/versions/ | python -c "import sys,json; print([ (v['version'],v['name']) for v in json.load(sys.stdin)['results']])"; curl -s https://api.dandiarchive.org/api/dandisets/$i/versions/draft/ | python -c "import sys,json; print(json.load(sys.stdin).get('description'))"; done; grep -l 'datasets:' claims/*.yaml | head -3
```

Result: not kept, because it reads the paper's text.

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p8.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p10.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p12.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd  sed -n 1,130p claims/arbabi-2023.yaml; for r in 14902233 14902292 15007957 16878095 16878134; do curl -s https://zenodo.org/api/records/$r | python -c "import sys,json; d=json.load(sys.stdin); print(d.get('title'), [(f['key'],f['size']) for f in d.get('files',[])][:8])"; done
```

Result: the fetched text is not kept.

**Agent**

Supplement figures are legible and settle several values. One last code check (simulation boundary handling, schema use of `datasets`), then I'll write the file.

**Agent calls Bash**

```bash
cd /tmp/claude-1001/code/thermonavigation-simulation; sed -n 20,188p ModelSimulations_fromExperiment.py; sed -n 1,140p ModelSimulations.py
```

```
def __init__(self, name:str,front: int, back:int, start_pos: int,end_pos:int):
        self.name=name
        self.front=front
        self.back=back
        self.start_pos=start_pos
        self.end_pos=end_pos


# Press the green button in the gutter to run the script.
if __name__ == '__main__':

    # For constant experiment simulations
    # data_folder = "[removed: a home directory path]/Desktop/Research/BehaviorExperiments/ZebraTrack/KAB_Pickles/Constant/"
    # cond='constant'
    # expts='F32_B32,F30_B30,F28_B28,F26_B26,F24_B24,F22_B22,F20_B20,F18_B18' # For constant experiment (T) simulations

    #For gradient experiment (TdT) simulations, uncomment this
    data_folder = "[removed: a home directory path]/Desktop/Research/BehaviorExperiments/ZebraTrack/KAB_Pickles/Gradient/"
    cond='gradient'
    expts='F26_B18,F32_B24' # For gradient experiment (TdT) simulations
[... 290 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/code/thermonavigation-simulation; grep -n 'def ' mainfunctions.py mm_bout_generator.py; sed -n 100,293p mm_bout_generator.py; cd  grep -rn "datasets" tools/*.py | grep -i claim | head; cat .github/workflows/papers.yml | grep -n 'claims_check\|datasets' | head; sed -n '/no such figure/p' /dev/null; grep -n 'inferred' claims/arbabi-2023.yaml | head -3
```

```
mainfunctions.py:28:def set_journal_style(plot_width_mm=30, plot_height_mm=30, margin_mm=10):
mainfunctions.py:63:    def remove_spines(ax):
mainfunctions.py:70:    def format_legend(ax):
mainfunctions.py:87:def PositionToTemp(StartTemp, EndTemp, curr_pos, start_pos=0, end_pos=1464):
mainfunctions.py:92:def ChamberTemps(exp_setup):
mainfunctions.py:108:def MeanAngles(angle_vals, start_pos, end_pos):
mainfunctions.py:118:def find_bout_start_end_by_peak(instant_speed: np.ndarray, spd_thresh: float, pk_width: int,
mainfunctions.py:166:def validate_trajectories(trajectories, thresh=0.05):
mainfunctions.py:175:def remove_edges(experiments, front_dist=0, back_dist=0, left_dist=0, right_dist=0):
mainfunctions.py:186:def VisualizeExperiment(track, exp="Unnamed", i="Unnumbered"):
mainfunctions.py:194:def fix_angle_trace(angles: np.ndarray, ad_thresh: float, max_ahead: int) -> np.ndarray:
mainfunctions.py:234:def edge_condition(curr_pos, xm, ym, angle):
mainfunctions.py:267:def move_virtual_fish(curr_pos, curr_angle, turn_angle, distance, interbout, boutlen):
mainfunctions.py:292:def find_t_dt_bin(t, dt):
mainfunctions.py:305:def FlipStates(turn_angles):
mainfunctions.py:318:def get_trajectories(positions,bout_start,bout_end):
mainfunctions.py:321:def normalizecolormap(start,end):
mainfunctions.py:324:def softmax(x):
mainfunctions.py:330:def collect_trajectories(df: pd.DataFrame, frame_rate=100, n_seconds=2):
mainfunctions.py:352:def FigurePlots():
[... 221 more lines not kept]
```

**Agent**

I have what I need, so I'm writing the claims file now with a small generator that handles the YAML quoting. The generator stays in the temporary directory.

**Agent calls Bash**

```bash
cat > /tmp/claude-1001/scr/gen.py <<'PYEOF'
import yaml, sys
OUT="claims/balakrishnan-2025.yaml"
HEADER='''# Claims for Balakrishnan & Haesemeyer (2025), "Behavioral and circuit principles of temperature
# gradient navigation", Current Biology, doi:10.1016/j.cub.2025.09.053, tested on its 14 datasets
# DANDI:000697 to 000708, 001337 and 001339.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The version of record as JATS from PubMed Central (PMC12579867), in
# paper/10.1016-j.cub.2025.09.053.txt (Summary, Results, Discussion, STAR Methods, legends of Figures
# 1 to 7), and the supplement (Figures S1 to S6 with legends, Table S1; its text is in the same file and
# its figures were looked at in the PDF). The images of the main Figures 1 to 7 were not supplied. Their
# claims rest on the text and legends, and a number or a significance mark shown only in a main figure
# is not given here and is named as not read. Video S1 was not seen.
#
# Code read (all public on GitHub, no data files opened).
# - haesemeyer/thermonavi_behavior at c9aa629 (bout calling, Figures 1, 2, 6, S1, S2, S6). "behavior code".
# - haesemeyer/thermonavi_stan at 47c9ac0 (Navigation model, Figures 5, S5). "Stan code".
# - haesemeyer/thermonavi_imaging at f8d6df3 (MINE, clustering, Figures 3, 4, 7, S3, S4). "imaging code".
# - kaarthik-balakrishnan/thermonavigation-simulation at a000007 (simulations). "simulation code".
#
# Data the paper used, as it reports them.
# - Gradient behavior, 30 minutes per larva (5 to 7 dpf, one per swim lane, two lanes of 200 by 50 mm),
#   position and heading tracked at 100 Hz. Cold regime 18 to 26 C (DANDI:000707, 72 fish) and hot regime
#   24 to 32 C (DANDI:000708, 34 fish), slope 0.4 C/cm. Low y is the hot end of the gradient.
# - Uniform temperature behavior at 16, 18, 20, 22, 24, 26, 28, 30, 32 and 34 C (DANDI:000697 to 000706, in
#   that order), 344 fish run and 317 passing the filter (Table S1).
# - Two-photon calcium imaging at 2.5 Hz of nuclear GCaMP6s, one fixed 18 minute temperature stimulus
#   (18 to 32 C at the sample) per plane. Medulla, 13 fish, 10 to 20 planes each (DANDI:001337).
#   Trigeminal ganglion, 10 fish, 4 to 6 planes each (DANDI:001339).
# The Key Resources Table cites version 0.250814.x of each (000697/0.250814.1911, 000698 and
# 000699/0.250814.1912, 000700 and 000701/0.250814.1913, 000702 and 000703/0.250814.1914, 000704 and
# 000705/0.250814.1915, 000706 and 001339/0.250814.1916, 001337/0.250814.1917, 000707/0.250814.1908,
# 000708/0.250814.1909).
#
# Outside the DANDI datasets. The paper also deposited derived data on Zenodo: processed gradient
# behavior with predicted activity (10.5281/zenodo.14902233), processed uniform behavior (14902292), MINE
# weights of the response types (15007957), posterior samples of the model (16878095) and simulations
# (16878134). All are computed from the recordings above, so claims are data: dataset and the criteria
# recompute them. The deposits can be pinned as inputs for a variant that tells a difference in the
# recordings from one in a fit. The photo-activatable GFP stacks (Figure 3G) are in no deposit listed.
#
# Method blocks used by the criteria, with their source. Where Methods and code differ the Methods are
# the main reading and the code the variant, unless said otherwise.
#
# BOUTS. (Methods, Swim bout identification; behavior code pre_processing.py.) Positions with jumps above
#   250 mm/s median filtered over 5 frames (code), Gaussian filter of SD 2 frames, speed per frame. Peaks of
#   at least 5 mm/s and at least 5 frames (50 ms) wide. Bout ends where acceleration drops below the
#   threshold. The Methods print 0.1 mm/s2 and do not say how acceleration is taken; the code stops when
#   the mean speed drop over 5 frames is below 0.1 mm/s per frame and speed is below 5 mm/s. The code also
#   drops bouts shorter than 80 ms or longer than 500 ms and bouts with missing frames, and holds the
#   heading across jumps above 1 rad that return within 10 frames. Two readings: (B-a) the code; (B-b)
#   0.1 mm/s2 as printed. The one whose bout totals agree better with Table S1 (claim
#   tables1-bout-counts) is used for all other claims, since Table S1 counts the paper's own bouts.
#   IBI is end of previous bout to start of current. Turn angle is mean heading of 5 frames after minus 5
#   frames before, wrapped to 180 degrees. Displacement is the distance between mean positions of the same
#   frames (code). Temperature is the mean of the 5 frames before the bout; Prev dT is the change in that
#   value from the previous bout (code; Methods, Assignment of stimulus features).
# FISH. (Methods, Quantification; code.) Gradient fish averaging below 1 bout/s and uniform fish below 1
#   bout per 1.5 s are excluded, counted before edge filtering. Table S1 gives 67 of 72 cold regime fish
#   passing, while the legends test n = 72. The filter as described is the main reading and all 72 the
#   variant. The two disagree in the paper; the author should report which the data support.
# EDGE. Bouts starting within 4 mm of the chamber sides are dropped (Methods). Chamber limits are the
#   extreme tracked positions pooled over passing fish, gradient and uniform fish apart (code).
# TRAJECTORIES. (Methods, Definition of continuous trajectories.) Runs of successive non-edge bouts with
#   IBI below 2 s. The code breaks on more than 2 s between bout starts (variant). Only runs of at least 3
#   bouts are used for model fits (Methods) and, in kinematics_compare.py, for Figures 1H, 2A, 2B, 2F to
#   2H, S1B to S1E and S2A, S2B, S2E (code). Figures 2E, 2I, S2C, S2D use all non-edge bouts (code).
# MODES. (Methods, Defining maneuvers; utils.augment_state_info.) Gradient direction is the cosine between
#   the displacement and the y axis, alignment its absolute value, aligned at 0.71 or more. A bout is
#   persistent when it and the previous bout are aligned the same way. A reversal is the bouts after an
#   aligned bout up to and including the first bout aligned the opposite way, when that comes within 10
#   bouts (Methods; the code uses fewer than 10, variant). All others are general.
# DIRECTION. For Figure 1, increasing and decreasing mean Prev dT above or below plus or minus the median
#   absolute Prev dT (about 0.052 C/bout). For Figure 2F to 2I they are the sign of the gradient direction
#   (Methods, Assignment of stimulus features).
# BINS2. 2 C temperature bins centred on 20, 22, 24, 26, 28, 30 C (gradient) and 16 to 34 C (uniform), one
#   mean per fish and bin, two-sided Wilcoxon rank-sum across fish, p times 6 bins (legends; code).
# BINS07. 20 bins of 0.7 C from 18 to 32 C (code).
# MODEL. (Methods, Markov model; swim_mode_MM_stim.stan.) Multinomial logistic transitions between the
#   modes, inputs T minus 25, dT, |dT|, |T|, T dT, T|dT|, |T|dT, persistent target pinned to 0; Constant
#   model with intercepts only. Normal priors with SD 10 on coefficients (after QR) and intercepts (code).
#   4,000 draws over 4 chains with Stan. Fit on trajectories of at least 3 bouts from both regimes, 4
#   trajectories to training then 1 to test, in file order (Methods). The Stan code puts the first of each 5
#   in the test set and drops the first bout of each trajectory before the length cut (variants). The
#   sampler and seed cannot change the outcome when chains converge; another sampler on the same posterior
#   is a standard substitute.
# EMISSION. (Methods, Emission models.) Per mode, turns as a mixture of a zero-mean Gaussian and mirrored
#   Gamma distributions, displacements and IBIs as Gamma with a GLM on the mean, inputs as listed there.
# SIMULATION. (Methods, Simulations; simulation code.) 200 simulated fish per gradient, 180,000 frames, 7
#   pixels/mm, 1464 by 320 pixels, random start, movement clipped to the edge. The code gives each bout 20
#   frames and drops the first 12,000 frames.
# KL. (Methods, Comparison of simulation.) Sum of P log(P/Q), natural log, P the fish, Q the simulation or a
#   uniform distribution, the outer 0.5 C at each end left out, bins of 0.14 C (code, 49 equal bins from
#   18.5 to 25.5 or 24.5 to 31.5). P as the average of per-fish distributions (Methods) or of pooled frames
#   (code); both are run. All frames of the passing fish.
# MINE. (Methods, Identification of neuron response types; imaging code.) Suite2P cells with iscell
#   probability above 0.5 (medulla) or at least 0.4 inside the ganglion mask (trigeminal), traces and
#   temperature interpolated to 5 Hz and standardised, MINE convolutional network with 50 samples (10 s) of
#   history, 150 epochs, trained on the first 2/3 (12 min) and tested on the last 1/3. Kept when the test
#   correlation is above 0.6 (Methods). For the trigeminal data the code uses 0.5 (variant).
# CLUSTERS. Greedy correlation clustering of standardised fluorescence (Methods; utilities.
#   greedy_corr_cluster). Open, two readings of the cutoff: (C-a) r = 0.5, as the Methods print; (C-b)
#   r = sqrt(0.5) = 0.71, as the code has it and as the dashed line in Figures S3C and S3I marks. Both are
#   run; where they differ C-b is the better supported, as two places in the paper's own output show it.
#   Medulla clusters need at least 25 neurons in at least 25 planes, trigeminal ones 5 neurons in 3 planes.
#   Cluster averages use deconvolved traces smoothed with SD 3 samples (code) for the medulla and
#   fluorescence for the ganglion. Types are named by matching their averages to the paper's
#   descriptions (cold adapting CA, hot H, hot and cooling HC, cold C, cold and cooling CC, hot and heating
#   HH, cold and heating CH); claims in this file never depend on the order in which clusters come out.
# ACTIVITY. (Methods, Prediction of neural activity; imaging code.) One MINE network per medulla type, 2 s of
#   history (10 samples), 1,000 epochs (code), fit to the cluster average on the first 2/3 of the stimulus.
#   Applied to the temperature trace of each gradient fish at 5 Hz.
#
# Tolerances are 10% of the reported value unless a claim says otherwise.
#
# Inconsistencies in the paper, named in the claims they touch: 72 or 67 cold regime fish (above); the
# Figure 1H legend prints "* p >= 0.05" where "<" must be meant; the Figure 2F legend and Methods name a rank
# sum test while the code runs a permutation test on the bin means; the Results say predicted persistence
# in the cold is longer for cooling, the opposite of Figure 2F (claim fig5f-persistence-contrast); the
# clustering cutoff (above).
'''
GR=['000707','000708']; CO=['000707']; HO=['000708']
UN=['000697','000698','000699','000700','000701','000702','000703','000704','000705','000706']
ME=['001337']; TG=['001339']; ALL=UN+GR; MG=ME+GR
C=[]
def E(q,v,t,u=None):
    d=dict(quantity=q,value=v,tolerance=t)
    if u:d['unit']=u
    return d
def S(test,p,rel=None,about=None,corr=None,n=None):
    d={}
    if about:d['about']=about
    d['test']=test; d['p']=p
    if rel:d['p_relation']=rel
    if corr:d['corrected']=corr
    if n:d['n']=n
    return d
def add(id,st,src,quote=None,ds=None,crit=None,exp=None,stat=None,dep=None,inf=None):
    d=dict(id=id,statement=st,source=src)
    if quote:d['quote']=quote
    if inf:d['inferred']=inf
    if stat:d['statistics']=stat
    if ds:d['datasets']=list(ds)
    if dep:d['depends_on']=dep
    if exp:d['expected']=exp
    if crit:d['criterion']=crit
    C.append(d)
NF="n = 72 fish below 24 C, 34 above 26 C, 106 between"
BC="bout-calling"
# ---------------- Table S1
temps=[16,18,20,22,24,26,28,30,32,34]
run=[30,32,34,30,30,32,44,40,40,32]; pas=[13,28,31,30,29,30,44,40,40,32]
tot=[17976,45732,71575,67357,80846,93853,160610,145827,150601,104513]
non=[16419,42581,60113,58900,65498,70648,111806,86418,85889,68011]
trj=[15872,41634,58865,58149,64348,69005,106956,79620,77309,62218]
ex=[]
for t,r,p in zip(temps,run,pas):
    ex+=[E(f'fish run, uniform {t} C',r,0),E(f'fish passing the swim frequency filter, uniform {t} C',p,1)]
ex+=[E('fish run, cold regime gradient',72,0),E('fish passing, cold regime gradient',67,1),
     E('fish run, hot regime gradient',34,0),E('fish passing, hot regime gradient',34,1)]
add('tables1-experiment-counts',
 'The study ran 72 larvae in the 18 to 26 C gradient, 34 in the 24 to 32 C gradient and 30 to 44 at each of ten uniform temperatures; 67, 34 and 13 to 44 of them passed the swim frequency filter.',
 'Table S1; Results, Larval zebrafish efficiently avoid hot and cold temperatures, paragraph 3',
 ds=ALL,exp=ex,dep=['tables1-bout-counts'],
 inf='Counts from Table S1. The Results state only the 72 and 34 gradient experiments.',
 crit='Count the larvae (one per swim lane) in each dataset, then those left by the filter (header, FISH). Fish run must match exactly, as a count of recordings; fish passing may differ by one, as bout detection near the frequency limit can move a fish. Reproduced when all 12 conditions match on both counts; partially reproduced when the counts run match and at least 8 of 12 counts passing do.')
ex=[]
for t,a,b,c in zip(temps,tot,non,trj):
    ex+=[E(f'total bouts, uniform {t} C',a,a/10),E(f'non-edge bouts, uniform {t} C',b,b/10),E(f'bouts in trajectories of 3 or longer, uniform {t} C',c,c/10)]
for k,a,b,c in(('cold regime',196297,123932,119136),('hot regime',105558,65076,62453)):
    ex+=[E(f'total bouts, {k}',a,a/10),E(f'non-edge bouts, {k}',b,b/10),E(f'bouts in trajectories of 3 or longer, {k}',c,c/10)]
for e in ex:e['tolerance']=round(e['tolerance'])
add('tables1-bout-counts',
 'The analysis identified 196,297 swim bouts in the cold regime and 105,558 in the hot regime, of which 123,932 and 65,076 lay away from the edges and 119,136 and 62,453 in continuous trajectories of three or more bouts, with corresponding counts for each uniform temperature.',
 'Table S1',ds=ALL,exp=ex,inf='Numbers only in Table S1; no sentence states them.',
 crit='Header blocks BOUTS, FISH, EDGE and TRAJECTORIES, summed over passing fish. Table S1 does not say whether total bouts are of all fish or of passing fish; both are readings. The acceleration threshold is open, with readings B-a and B-b. Reproduced when, under one combination, all 36 counts are within 10%; partially reproduced when at least 24 are.')
# ---------------- Fig 1
add('fig1c-displacement-rises','In uniform temperatures the displacement per bout increases with temperature, shown by a rightward shift of its distribution from 16 to 26 to 34 C.',
 'Results, Larval zebrafish efficiently avoid hot and cold temperatures, paragraph 2; Figure 1C',
 'As temperatures increased, the displacement per bout increased ( Figure 1C ) while IBIs decreased',['000697','000702','000706'],
 'Per passing fish, the density of the displacement of non-edge bouts in 99 bins from 0 to 10 mm, averaged over fish (constant_temp_analysis.py). The paper gives no test or measure of the shift. Readings: (a) the mean, (b) the median of the averaged distribution. Reproduced when the order is 16 < 26 < 34 C under both; partially reproduced when 34 C is the largest under both but 16 and 26 C are not in order. All ten temperatures are shown.')
add('fig1d-ibi-falls','In uniform temperatures interbout intervals decrease with temperature, shown by a leftward shift of their distribution from 16 to 26 to 34 C.',
 'Results, Larval zebrafish efficiently avoid hot and cold temperatures, paragraph 2; Figure 1D',
 'while IBIs decreased ( Figure 1D ) as evidenced by rightward and leftward shifts in the respective distributions',['000697','000702','000706'],
 'As fig1c-displacement-rises, for the IBI in 50 bins from 0 to 1500 ms (constant_temp_analysis.py). Reproduced when the order is 16 > 26 > 34 C under both the mean and the median of the averaged distribution; partially reproduced when only 16 C is separated from the other two.')
add('fig1e-turns-increase','In uniform temperatures the share of straight swims falls at higher temperatures while the prevalence and the angles of turns increase.',
 'Results, Larval zebrafish efficiently avoid hot and cold temperatures, paragraph 2; Figure 1E',
 'the number of straight swims was reduced at higher temperatures while the prevalence and angles of turns increased',['000697','000702','000706'],
 'Non-edge bouts of passing fish. A bout is a turn when its absolute turn angle is above 5 degrees (Methods, Swim bout identification). The panel legend names no cutoff and the code draws lines at 10 degrees on this panel; 10 degrees is a second reading. Per fish, the fraction of turns and the mean absolute angle of turns, then the mean over fish. Reproduced when both rise in the order 16 < 26 < 34 C under both cutoffs; partially reproduced when both are higher at 34 than at 16 C but the order is broken, or when only one of the two measures rises.')
add('fig1fg-occupancy','In gradients larvae avoid both hot and cold. They spend most of their time between 24 and 26 C, and occupancy below 22 C or above 28 C is less than a fifth of its peak.',
 'Results, Larval zebrafish efficiently avoid hot and cold temperatures, paragraph 3; Figures 1F and 1G',
 'larval zebrafish spent most of their time in a region from 24°C to 26°C and avoided temperatures below 22°C or above 28°C where their occupancy was less than a fifth of the peak',GR,
 'Per passing fish, the density of the temperature at every frame after the first 5 minutes in 0.25 C bins from 18 to 32 C, averaged over fish and divided by its largest bin (Methods, Gradient occupancy; burn-in and bins from gradient_analysis.py). Reproduced when the peak bin of each regime lies in 24 to 26 C, every bin below 22 C (cold regime) and above 28 C (hot regime) is below 0.2, and 24 to 26 C holds more time than any other 2 C range of each regime. Partially reproduced when the peaks hold and the mean occupancy of the outer range is below 0.2 in one regime only, or some of its bins are above 0.2. All frames without the burn-in are a variant.')
add('figs1a-thigmotaxis','In uniform temperatures larvae spend exaggerated time near the ends of the chamber.',
 'Results, Larval zebrafish efficiently avoid hot and cold temperatures, paragraph 3; Figure S1A',
 'is due to thigmotaxis, 29 which was also observable in uniform temperature profiles',UN,
 'Occupancy along y for passing uniform fish pooled over temperatures, frames after the first 5 minutes, 14 equal bins between the extreme positions, averaged over fish and divided by the largest bin (constant_temp_analysis.py). Reproduced when both end bins exceed every bin of the central half of the chamber by more than the sum of their bootstrap standard errors across fish; partially reproduced when one end does.')
add('figs1b-ibi-shorter-in-gradient','Below 22 C larvae have shorter interbout intervals in a gradient than at uniform temperatures; the figure marks the 20 and 22 C bins as significant and no other.',
 'Results, Larval zebrafish efficiently avoid hot and cold temperatures, paragraph 4; Figure S1B',
 'IBIs were significantly shortened below 22°C, and displacements significantly lengthened when zebrafish were exploring a gradient',ALL,
 'Per fish mean IBI by temperature (header, BINS2), gradient against uniform fish. Reproduced when the corrected p is below 0.05 with the gradient shorter in both the 20 and 22 C bins. Partially reproduced when only one is. The outcome of the other four bins, unmarked in the figure, is reported in the notes.',
 stat=[S('Wilcoxon rank-sum test',0.001,'<','gradient against uniform, 20 and 22 C bins','Bonferroni','30 to 40 uniform fish per bin; '+NF)])
add('figs1c-displacement-longer-in-gradient','Swims are longer in a gradient than at the same uniform temperature, significantly so in the bins from 20 to 28 C.',
 'Results, Larval zebrafish efficiently avoid hot and cold temperatures, paragraph 4; Figure S1C',
 'displacements significantly lengthened when zebrafish were exploring a gradient',ALL,
 'As figs1b-ibi-shorter-in-gradient, for displacement. The marked bins are read from Figure S1C. Reproduced when the corrected p is below 0.05 with the gradient longer in the 20, 22, 24, 26 and 28 C bins; partially reproduced when it is in at least two of them, including 20 or 22 C.',
 stat=[S('Wilcoxon rank-sum test',0.001,'<','gradient against uniform, 20 to 28 C bins','Bonferroni','30 to 40 uniform fish per bin; '+NF)])
add('median-delta-t','The median absolute temperature change per swim bout in the gradients is about 0.052 C.',
 'STAR Methods, Assignment of stimulus features to swim bouts, paragraph 2',
 'the median absolute temperature change (~ 0.052 °C/bout) was used as a cutoff',GR,
 'Median of the absolute Prev dT over all bouts in trajectories of at least 3 bouts, both regimes pooled (header, BOUTS and TRAJECTORIES; kinematics_compare.py).',
 exp=[E('median absolute temperature change per bout',0.052,0.0052,'C')])
add('figs1de-temperature-change-range','Within the gradients larvae experience temperature changes of up to 0.2 C in a swim bout, corresponding to 1.0 C/s.',
 'Results, Larval zebrafish efficiently avoid hot and cold temperatures, paragraph 4; Figures S1D and S1E',
 'larval zebrafish experienced temperature changes of up to 0.2°C in a given swim bout corresponding to 1.0°C/s',GR,
 'Prev dT of all bouts in trajectories of at least 3 bouts, and Prev dT divided by the duration of the bout (stop minus start plus one frame), as in kinematics_compare.py. "Up to" is open: (a) the edge of the bulk, taken as the 99th percentile of the absolute value; (b) the absolute maximum. The percentile is a standard choice. Reproduced when, under one reading, both values are within 25% of 0.2 C and 1.0 C/s; the wider bound is used because the figures plot to 0.25 C and the phrase is approximate.')
add('fig1h-turns-larger-when-heating-in-hot','Above the preferred temperature, turns are significantly larger after a swim that raised the temperature than after one that lowered it.',
 'Results, Larval zebrafish efficiently avoid hot and cold temperatures, paragraph 4; Figure 1H',
 'when larval zebrafish were above their preferred temperature and experienced a temperature increase during a swim bout, they significantly increased the turn magnitude of the next swim',GR,
 'Per fish mean absolute turn angle of turns (above 5 degrees, Methods) by temperature and DIRECTION as for Figure 1, increasing against decreasing (header, BINS2). Which bins the figure marks was not read. Reproduced when at least one of the 28 and 30 C bins has corrected p below 0.05 with increasing larger, and the other has the same sign. Partially reproduced when the sign holds in both without significance.',
 stat=[S('Wilcoxon rank-sum test',0.001,'<','increasing against decreasing, marked bins (*** in the legend; the legend also defines *)','Bonferroni',NF)])
add('fig1h-turns-larger-when-cooling-in-cold','In cold temperatures, turns are significantly larger after a swim that lowered the temperature.',
 'Results, Larval zebrafish efficiently avoid hot and cold temperatures, paragraph 4; Figure 1H',
 'Whenever a swim bout led to a decrease in temperature, the next swim had a significantly increased turn magnitude',GR,
 'As fig1h-turns-larger-when-heating-in-hot, for the 20 and 22 C bins with decreasing larger. The bins the figure marks were not read.',
 stat=[S('Wilcoxon rank-sum test',0.001,'<','decreasing against increasing, marked bins (*** in the legend; the legend also defines *)','Bonferroni',NF)])
NP='Nonparametric simulation (Methods, Simulations; header, SIMULATION). Bouts of the gradient experiments binned by temperature (0.5 C) and Prev dT (0.05 C); each step draws a bout at random from the bin closest to the current state and applies its turn, displacement and next IBI. '
KT=' The uniform divergence depends on the fish alone and has 10%.'
add('figs1g-nonparametric-hot','A simulation that draws swims by temperature and previous temperature change largely explains hot avoidance (KL divergence from the fish 0.009, against 0.128 for a uniform distribution).',
 'Results, Larval zebrafish efficiently avoid hot and cold temperatures, paragraph 5; Figure S1G',
 'the influence of temperature on swim kinematics largely explains how larval zebrafish avoid hot temperatures',GR,
 NP+'KL as in the header. The bouts are those of both regimes, as the Methods say "bout data from the gradient experiments".'+KT+' The simulation is a random draw near zero and the paper gives no spread, so its tolerance is wide (0.02, still less than a quarter of the uniform value). Reproduced when both are within tolerance; partially reproduced when the simulation is below the uniform but one value is not.',
 exp=[E('KL divergence of the simulation, hot regime',0.009,0.02),E('KL divergence of a uniform distribution, hot regime',0.128,0.0128)])
add('figs1h-nonparametric-cold','The same simulation does not capture cold avoidance well (KL divergence from the fish 0.174, against 0.211 for a uniform distribution).',
 'Results, Larval zebrafish efficiently avoid hot and cold temperatures, paragraph 5; Figure S1H',
 'the simulations did not capture cold avoidance well',GR,
 'As figs1g-nonparametric-hot, for the cold regime, with 10% on both values. Reproduced when both are within tolerance; partially reproduced when the simulation divergence is at least half the uniform one, so that cold avoidance is still poorly captured, but a value is off.',
 exp=[E('KL divergence of the simulation, cold regime',0.174,0.0174),E('KL divergence of a uniform distribution, cold regime',0.211,0.0211)])
# ---------------- Fig 2
add('fig2a-displacement-autocorrelation','Displacements of successive swims are correlated, and the correlation depends on temperature.',
 'Results, Cold avoidance behavior is organized into longer-term modes, paragraph 1; Figure 2A',
 'we observed stimulus-dependent autocorrelations between displacements and turn angles of successive swims',ALL,
 'Per fish and 2 C bin, the Pearson correlation of the displacements of successive bouts within trajectories of at least 3 bouts, for uniform fish and for gradient fish at bouts with an absolute Prev dT below the median (code, "Gradient steady"); at least 2 pairs per fish and bin; bootstrap across fish of the median. The paper reports no test of the dependence on temperature. Reproduced when the median correlation is above zero in every bin of both conditions and, in at least one condition, the highest and lowest bins differ by more than twice their combined bootstrap standard error, a standard choice; partially reproduced when only the first part holds.')
add('fig2a-uniform-equals-gradient','The correlation of successive displacements does not differ between uniform and gradient experiments at matched temperatures.',
 'Figure 2A, legend','Correlation of successive bout displacements at different temperatures in uniform (green) and gradient (purple) experiments. ... n.s. indicates p ≥ 0.05',ALL,
 'A claim of absence, on the test of the legend, a rank-sum test across fish per bin with Bonferroni correction. Values as in fig2a-displacement-autocorrelation. The figure was not seen, so whether n.s. covers every bin is not known; it is read as covering all, as no other mark is defined in the legend. The code multiplies p by the ten uniform bins while the gradient fills six of them; both 6 and 10 are run and the code is a variant. Reproduced when no shared bin has corrected p below 0.05; not reproduced when any does.',
 stat=[S('Wilcoxon rank-sum test',0.05,'>','uniform against gradient, per bin (printed as p at or above 0.05)','Bonferroni','30 to 40 uniform fish per bin; '+NF)],dep=['fig2a-displacement-autocorrelation'])
add('fig2b-turn-autocorrelation','Turn angles of successive swims are correlated, in a way that depends on the temperature stimulus.',
 'Results, Cold avoidance behavior is organized into longer-term modes, paragraph 1; Figure 2B',
 'we observed stimulus-dependent autocorrelations between displacements and turn angles of successive swims',GR,
 'Per fish and BINS2 bin, the correlation of the signed angles of successive bouts, both above 5 degrees (Methods), in trajectories of at least 3 bouts, by DIRECTION as for Figure 1. The legend sorts pairs by the temperature change "during the first swim in the pair", which in the code is the Prev dT of the second bout. Rank-sum tests, increasing against decreasing. The legend marks n.s. bins and the figure was not seen, so which bins differ is not known. Reproduced when the median correlation is above zero in most of the 12 values and either at least one bin has corrected p below 0.05 or, within a direction, the highest and lowest bins differ by more than twice their combined bootstrap standard error (standard choice). Partially reproduced when only the first part holds.')
add('fig2e-alignment-by-temperature','Swims are more aligned to the gradient than chance at colder temperatures and less aligned than chance above 30 C.',
 'Results, Cold avoidance behavior is organized into longer-term modes, paragraph 2; Figure 2E',
 'at colder temperatures, swims were more aligned to the gradient than chance, while they were less aligned than chance above 30°C',GR,
 'Per passing fish, mean gradient alignment (header, MODES) of non-edge bouts in 0.5 C bins from 18 to 32 C, averaged over fish with a bootstrap across fish; chance is 0.64, the mean absolute cosine of a random direction (gradient_analysis.py). "Colder" is read as below 22 C, the avoided range of the Results. Reproduced when every bin below 22 C is above 0.64 and every bin above 30 C below it; partially reproduced when the averages over these ranges are on those sides but single bins are not, or only one range holds.')
add('figs2a-uniform-alignment','In uniform temperatures alignment to the long axis of the chamber is above chance and does not depend on position.',
 'Results, Cold avoidance behavior is organized into longer-term modes, paragraph 2; Figure S2A',
 'In uniform temperature experiments alignment was independent of chamber position but greater than chance',UN,
 'Per fish mean alignment in y bins 25 to 75, 75 to 125, 125 to 150 and 150 to 175 mm, trajectories of at least 3 bouts, median over fish (kinematics_compare.py), against 0.64. The paper names no test for the independence. Figure S2A itself spans about 0.73 to 0.77. Reproduced when all four bins are above 0.64 by more than two bootstrap standard errors and their range is smaller than the smallest excess over 0.64; partially reproduced when only the first part holds. The bound on the range is a choice made here, and the range is reported.')
add('fig2f-persistence-highest-cold-improving','Persistent trajectories are longest, on average more than 6 bouts, in the cold when the fish swims toward increasing temperatures.',
 'Results, Cold avoidance behavior is organized into longer-term modes, paragraph 3; Figure 2F',
 'The average persistence length was highest (> 6 bouts) in the cold when context was improving (increasing temperatures; Figure 2F )',GR,
 'Mean length in bouts of persistent stretches by the temperature at their start (header, BINS07 and DIRECTION as for Figure 2), trajectories of at least 3 bouts, bootstrap across stretches. The Methods define a stretch as the aligned bouts, at least two; the code counts from the second aligned bout to the first bout after the stretch, which gives the same length inside a trajectory (kinematics_compare.persistence_analysis, variant). Reproduced when the largest bin mean over both directions lies below 25 C, for increasing temperatures, and is above 6; partially reproduced when the location holds but the value is 6 or less.')
FT=S('Wilcoxon rank-sum test',0.001,'<','decreasing against increasing, marked bins','Bonferroni','8,811 trajectories for decreasing and 8,646 for increasing temperatures')
FC=' Test, as the legend and Methods have it, a rank-sum test across stretches per bin times 20 bins. The code runs a permutation test on bin means (100,000 shuffles); it is a variant. The bins the figure marks were not read; the Limitations say the modulation is consistent only below 23 and above 27 C, so these ranges are tested. '
add('fig2f-worsening-shortens-cold','In the cold, persistence is significantly shorter when the fish swims toward decreasing temperatures, by up to 4 bouts.',
 'Results, Cold avoidance behavior is organized into longer-term modes, paragraph 3; Figure 2F',
 'During worsening context in the cold, persistence length was significantly reduced',GR,
 'Lengths as in fig2f-persistence-highest-cold-improving.'+FC+'Reproduced when at least one bin below 23 C has corrected p below 0.05 with decreasing shorter, most bins below 23 C have that sign, and the largest difference is within tolerance. Partially reproduced when the significance and sign hold but the size does not. The tolerance is one bout, as "up to 4 bouts" is rounded and rests on single bins.',
 exp=[E('largest difference between directions below 23 C',4,1,'bouts')],stat=[FT],dep=['fig2f-persistence-highest-cold-improving'])
add('fig2f-context-in-hot','Above the preferred temperature the modulation is smaller, up to 2 bouts, and persistence is longer toward decreasing temperatures.',
 'Results, Cold avoidance behavior is organized into longer-term modes, paragraph 3; Figure 2F',
 'the dependence on context was maintained such that decreasing temperatures had a longer persistence length above the preference',GR,
 'As fig2f-worsening-shortens-cold, for the bins above 27 C with decreasing longer.'+' Reproduced when most bins above 27 C have that sign, the mean over them is longer for decreasing by more than two bootstrap standard errors, and the largest difference is within tolerance and below that in the cold. Partially reproduced when the sign holds but a size does not. The tolerance of one bout is as in the cold.',
 exp=[E('largest difference between directions above 27 C',2,1,'bouts')],dep=['fig2f-persistence-highest-cold-improving'])
add('fig2f-trajectory-counts','The persistence analysis rests on 8,811 persistent trajectories toward decreasing and 8,646 toward increasing temperatures.',
 'Figure 2F, legend','n = 8,811 trajectories for decreasing, n = 8,646 trajectories for increasing temperatures',GR,
 'Number of persistent stretches in both regimes by the direction of their first bout, as in fig2f-persistence-highest-cold-improving. Both the minimum trajectory length of 3 bouts and none are run, as the legend does not say.',
 exp=[E('persistent trajectories, decreasing temperatures',8811,881),E('persistent trajectories, increasing temperatures',8646,865)])
add('figs2b-uniform-persistence','In uniform temperatures swim direction changes persistence length by less than half a bout.',
 'Results, Cold avoidance behavior is organized into longer-term modes, paragraph 3; Figure S2B',
 'modulation by swim direction in uniform experiments was less than half a bout',UN,
 'Persistence length as for Figure 2F, by y position at the start (bins 25, 75, 125, 150, 175 mm) and the sign of y movement, all temperatures pooled (kinematics_compare.py). Reproduced when the absolute difference between directions is below 0.5 bouts in all four bins; partially reproduced when it is in three.')
add('figs2c-reversal-length','Reversals take on average 4 to 6 swim bouts at all temperatures, whatever the direction of travel.',
 'Results, Cold avoidance behavior is organized into longer-term modes, paragraph 4; Figure S2C',
 'The average length of reversals was 4–6 swim bouts irrespective of context',GR,
 'For every passage from one aligned direction to the opposite within a trajectory, the bouts from the last bout aligned the old way to the first aligned the new way, both counted, binned by the temperature at the end (header, BINS07; gradient_analysis.py). The code sets no maximum length here; the 10 bout limit of the Methods is a second reading. A claim of absence on the test of the legend, a permutation test of the bin means between directions (10,000 shuffles, times 20 bins). Reproduced when no bin has corrected p below 0.05 and the average over all reversals lies in 3.6 to 6.6 bouts (the range widened by 10%) for both directions. Not reproduced when a bin is significant under the code\'s reading, which the legend counts support or not (2,843 and 2,426 reversals).',
 stat=[S('bootstrap hypothesis test across trajectories',0.05,'>','decreasing against increasing (printed as at or above 0.05)','Bonferroni','2843 trajectories for decreasing and 2426 for increasing temperatures')])
add('figs2d-reversal-handedness','Across reversals 85% of bouts turn in the same direction, regardless of temperature or context.',
 'Results, Cold avoidance behavior is organized into longer-term modes, paragraph 4; Figure S2D',
 'across reversals 85% of bouts turned in the same direction, regardless of temperature or context',GR,
 'Reversals as in figs2c-reversal-length. Handedness is open: (a) the legend, the fraction of bouts whose turn angle has the main sign of the reversal; (b) the code, the fraction of steps in the cosine of the displacement direction with the main sign. Mean over all reversals. Reproduced when the mean is within tolerance under one reading and, under the same reading, the means of the two directions and of the reversals below and above 25 C are too. The paper reports no test of the independence.',
 exp=[E('mean fraction of bouts turning in the main direction',0.85,0.085)],dep=['figs2c-reversal-length'])
add('reversals-within-ten-bouts','90% of reversals are completed within 10 swim bouts.',
 'STAR Methods, Defining maneuvers and swim modes, paragraph 2',
 '90% of such reversals were completed within 10 swim bouts',GR,
 'Share of the reversals of figs2c-reversal-length, without a maximum length, that take at most 10 bouts. Counting the starting aligned bout (Methods, "all bouts that started with the fish aligned") or not are both run. The Methods do not say whether uniform experiments are included; gradient fish are used, as for the paper\'s modes.',
 exp=[E('fraction of reversals completed within 10 bouts',0.9,0.09)],dep=['figs2c-reversal-length'])
RP='Reversal initiation probability is, among aligned bouts in trajectories of at least 3 bouts, the share followed by a reversal (header, MODES), by the temperature of the aligned bout and its direction (header, BINS07; kinematics_compare.reversal_analysis). '
add('fig2g-reversal-trends','Between 18 and 30 C the probability of initiating a reversal falls about 2-fold when swimming toward decreasing temperatures and rises about 6-fold when swimming toward increasing temperatures.',
 'Results, Cold avoidance behavior is organized into longer-term modes, paragraph 4; Figure 2G',
 'the reversal initiation probability after a temperature decrease dropped around 2-fold, while the probability to initiate reversals after a temperature increase increased around 6-fold',GR,
 RP+'How the fold change is taken is open: (a) the first bin (18 to 18.7 C) against the bin that ends nearest 30 C (29.2 to 29.9 C); (b) the largest against the smallest bin within 18 to 30 C. "Around" is given in whole folds, so the tolerances are half a fold for 2 and a third for 6, as the value at 18 C rests on few reversals. Reproduced when both are within tolerance under one reading; partially reproduced when both trends have the stated direction under (a).',
 exp=[E('fold decrease, toward decreasing temperatures',2,0.5),E('fold increase, toward increasing temperatures',6,2)])
add('fig2g-context-flips','Below the preferred temperature reversals are initiated more often when swimming toward decreasing temperatures, and above it more often when swimming toward increasing temperatures.',
 'Results, Cold avoidance behavior is organized into longer-term modes, paragraph 4; Figure 2G',
 'below the preference, the initiation probability was higher for temperature decreases while this relationship flipped above the preference',GR,
 RP+'Binomial test per bin of the reversals in one direction against the proportion of the other, times 20 bins (legend; the code tests increasing against the decreasing proportion and prints no correction, so uncorrected p is a variant). The bins the figure marks were not read. Reproduced when at least one bin below 23 C and one above 27 C have corrected p below 0.05 in the stated direction, and most bins on each side have the stated sign. Partially reproduced when this holds on one side only.',
 stat=[S('binomial test',0.001,'<','increasing against decreasing, marked bins (*** in the legend; * marks p < 0.05)','Bonferroni','185 to 10,043 per bin')],dep=['fig2g-reversal-trends'])
add('fig2h-reversal-preference-cold','At comparable distances from the preferred temperature, worsening context favors reversals more below the preference than above it.',
 'Results, Cold avoidance behavior is organized into longer-term modes, paragraph 4; Figure 2H',
 'at comparable distances from the preference, reversals were more favored during worsening context below the preferred temperature than above',GR,
 'Preference index per BINS07 bin, (worsening minus improving) over (worsening plus improving) initiation probability of fig2g-reversal-trends, for bins below and above 25 C, paired by distance. Test of the legend as in the code, the mean paired difference cold minus hot against 10,000 shuffles of the direction labels, one-sided. Reproduced when the mean difference is positive with p below 0.05; the notes say whether p is below 0.001.',
 stat=[S('bootstrap hypothesis test',0.001,'<',None,None,'50,484 trajectories in the cold and 48,675 in the hot regime')],dep=['fig2g-reversal-trends'])
TL='Stretches from the first aligned bout to the first bout aligned the opposite way, within a trajectory (utils.split_reversal_trajectories, all lengths), by the direction and temperature of the first bout, length in bouts. Temperature ranges from gradient_analysis.py: 19 to 22 C (cold), 24 to 28 C (near preference), 28 to 31 C (hot). '
add('fig2i-cold-trajectories','In the cold, larvae swimming away from the preference often reverse within fewer than ten bouts, while those swimming toward it often keep their direction for more than 20.',
 'Results, Cold avoidance behavior is organized into longer-term modes, paragraph 4; Figure 2I, top',
 'reversals were often initiated within fewer than ten swim bouts when zebrafish were swimming away from the preference, while larvae often maintained direction for more than 20 bouts when swimming toward the preference',GR,
 TL+'"Often" is not defined. Reproduced when most stretches away from the preference are shorter than ten bouts, and the share longer than 20 is higher toward the preference than away from it, with a bootstrap 95% interval of the difference that excludes zero. The shares are reported.')
add('fig2i-near-preference','Near the preferred temperature the length of trajectories until reversal does not depend on swim direction.',
 'Results, Cold avoidance behavior is organized into longer-term modes, paragraph 4; Figure 2I, middle',
 'Near the preferred temperature, direction within the gradient did not influence the length of trajectories until reversal',GR,
 TL+'The paper shows this as trajectories and reports no test, so the size is judged. Reproduced when, in 24 to 28 C, the difference between directions in mean length is less than half of that in 19 to 22 C; the bound is a choice made here. A rank-sum test between directions is shown.',dep=['fig2i-cold-trajectories'])
add('fig2i-hot-trajectories','At hot temperatures the number of bouts until reversal is reduced for trajectories away from the preference.',
 'Results, Cold avoidance behavior is organized into longer-term modes, paragraph 4; Figure 2I, bottom',
 'At hot temperatures, the amount of swim bouts until reversal was again reduced for trajectories away from the preference',GR,
 TL+'Reproduced when, in 28 to 31 C, the mean length is shorter toward increasing than toward decreasing temperatures, with a bootstrap 95% interval across stretches that excludes zero; partially reproduced when only the sign holds.',dep=['fig2i-cold-trajectories'])
add('figs2e-uniform-reversals','In uniform temperatures the reversal probability is barely modulated by chamber position and swim direction.',
 'Results, Cold avoidance behavior is organized into longer-term modes, paragraph 4; Figure S2E',
 'In uniform temperature experiments, reversal probability was barely modulated by chamber position and swim direction',ALL,
 RP+'For uniform fish the bins are y position (25, 75, 125, 150, 175 mm) and the sign of y movement. No test is reported; Figure S2E shows values of about 0.03 to 0.05. "Barely" is judged against the gradient: reproduced when the ratio of the largest to the smallest of the eight values is below 2, the smaller of the two fold changes the paper reports for the gradient, and the largest difference between directions in a bin is below the largest in the gradient. Partially reproduced when only the second holds.',dep=['fig2g-reversal-trends'])
add('figs2f-uniform-trajectories','In uniform temperatures, trajectories until reversal are not modulated by direction when they start from the chamber positions used for the gradient analysis.',
 'Results, Cold avoidance behavior is organized into longer-term modes, paragraph 4; Figure S2F',
 'trajectories until reversal were not modulated by direction in uniform temperatures',ALL,
 TL+'For uniform fish the starts are y 25 to 100 mm and 100 to 175 mm (constant_temp_analysis.py; Figure S2F). The paper reports no test. Reproduced when, in both ranges, the difference between directions in mean length is less than half of the difference in the cold range of the gradient; the bound is a choice made here. The arena leaves more room on one side of each start range, so lengths may differ for that reason, and the notes give the sign.',dep=['fig2i-cold-trajectories'])
# ---------------- Fig 3
add('fig3-segmented-neurons','Suite2p segmented on average 5,298 neurons per fish in the medulla and 31 in the trigeminal ganglia.',
 'Results, Temperature neurons in the medulla tile temperature space, paragraph 1',
 'Suite2p segmented, on average, 5,298 neurons within the medulla in each experimental fish and 31 neurons within the trigeminal ganglia',ME+TG,
 'Mean over fish of the neurons summed over planes. Which segmented units count is open: (a) units that pass the iscell cutoff of the code (header, MINE), within the ganglion mask for the trigeminal data; (b) all segmented units. Whether 31 is per fish or per plane is not stated; per fish is the main reading, as for the medulla.',
 exp=[E('segmented medulla neurons per fish',5298,529.8),E('segmented trigeminal neurons per fish',31,3.1)])
add('fig3bc-seven-medulla-types','Clustering of the temperature-encoding neurons of the medulla gives seven response types.',
 'Results, Temperature neurons in the medulla tile temperature space, paragraph 2; Figures 3B and 3C',
 'Within the medulla, correlation-based clustering 34 identified seven response types',ME,
 'Header, MINE and CLUSTERS, with readings C-a and C-b. The number of clusters must be seven, a count, so the tolerance is zero. Partially reproduced when the number is five to nine and at least five of the types described in fig3def-types-tile-stimulus are found. MINE fits start from random weights; the seed is that of the claim.',
 exp=[E('response types in the medulla',7,0)])
add('fig3def-types-tile-stimulus','The response types encode distinct features of the stimulus and split around the preferred temperature: some respond only in the cold or only in the warmth, others to temperature change while cold or while hot.',
 'Results, Temperature neurons in the medulla tile temperature space, paragraph 2; Figures 3D to 3F; Discussion, The neural basis of thermoregulatory decisions, paragraph 1',
 'Each of the seven response types encoded distinct features of the temperature stimulus, such as only responding during cold temperatures',ME,
 'For each cluster average, the mean activity over stimulus samples below and above 25 C (the preferred temperature) and with falling and rising temperature. The paper describes the types from the traces and gives no measure; this one is fixed here. Reproduced when four types are more active below 25 C (CA, C, CC, CH) and three above (H, HC, HH), and among them one cold type is more active on cooling (CC), one cold type on heating (CH), one hot type on cooling (HC) and one on heating (HH), each comparison made within its temperature range. Partially reproduced when types active below and above 25 C are both found with at least two of the four change-selective types.',dep=['fig3bc-seven-medulla-types'])
add('fig3-more-cold-neurons','More medulla neurons respond below the preferred temperature (711 per fish on average) than above it (86 per fish).',
 'Results, Temperature neurons in the medulla tile temperature space, paragraph 2; Figure 3C',
 'significantly more neurons responded at temperatures below the preference (711 neurons on average per fish) than above the preference (86 neurons on average per fish',ME,
 'Neurons per fish in the cold types (CA, C, CC, CH) and the hot types (H, HC, HH), as in the imaging code, over 13 fish; rank-sum test. Reproduced when both means are within 10% and p is below 0.05; partially reproduced when p is below 0.05 with more cold neurons but a mean is off.',
 exp=[E('cold-responsive neurons per fish',711,71.1),E('hot-responsive neurons per fish',86,8.6)],
 stat=[S('Wilcoxon rank sum test',0.0004,n='13 fish')],dep=['fig3bc-seven-medulla-types'])
add('figs3e-types-in-most-fish','Every medulla response type is found in more than half of the fish.',
 'Results, Temperature neurons in the medulla tile temperature space, paragraph 2; Figure S3E',
 'all neuron types were identified in more than half of the fish',ME,
 'Fraction of the 13 fish with at least one neuron of each type (imaging code). Reproduced when it is above 0.5 for every type; partially reproduced when for all but one or two.',dep=['fig3bc-seven-medulla-types'])
add('figs3c-unclustered-low-correlation','Temperature neurons left out of the clusters have low pairwise correlations.',
 'Results, Temperature neurons in the medulla tile temperature space, paragraph 2; Figure S3C',
 'unclustered neurons had overall low pairwise correlations',ME,
 'Distribution of the pairwise correlations of the fluorescence of neurons above the MINE cutoff but in no cluster. Reproduced when the median absolute correlation is below 0.5 and fewer than 5% of pairs exceed the clustering cutoff in use. The figure marks the cutoff; the 5% is a standard choice.',dep=['fig3bc-seven-medulla-types'])
add('figs3dj-decorrelated-in-medulla','Responses of different types are weakly correlated in the medulla and more correlated in the trigeminal ganglion.',
 'Results, Temperature neurons in the medulla tile temperature space, paragraph 3; Figures S3D and S3J',
 'responses across types were more correlated in the trigeminal ganglion ( Figure S3J ) than in the medulla',ME+TG,
 'Correlations between the average responses of the types (deconvolved in the medulla, fluorescence in the ganglion, as in the code). How the two sets are compared is open: (a) the mean absolute off-diagonal correlation, since Figure S3J has strong correlations of both signs; (b) the mean signed one. Reproduced when the ganglion is higher under both and the medulla mean absolute value is below 0.5; partially reproduced when only (a) holds. No test is reported.',dep=['fig3bc-seven-medulla-types','fig3hi-three-trigeminal-types'])
NLT=' Computed as in the MINE Taylor expansion of the network at the mean stimulus (imaging code nonlin_HtColdFlow_S2P_hindbrain.py). Over clustered neurons (code); over all neurons above the MINE cutoff is a second reading, as the text says "most neurons". The tolerance is 0.05, as the paper rounds to tens of percent.'
add('figs3f-mostly-nonlinear','For only 10% of temperature neurons of the medulla does a linear approximation explain at least half of the response variance.',
 'Results, Temperature neurons in the medulla tile temperature space, paragraph 2; Figure S3F',
 'For only 10% of neurons a linear approximation explained at least 50% of the variance of the response',ME,
 'Share of neurons whose first-order approximation of the fitted network has R2 above 0.5.'+NLT,
 exp=[E('fraction of neurons with linear R2 of at least 0.5',0.10,0.05)],dep=['fig3bc-seven-medulla-types'])
add('figs3g-higher-order','Among the nonlinear neurons fewer than 30% are explained by a second-order approximation.',
 'Results, Temperature neurons in the medulla tile temperature space, paragraph 2; Figure S3G',
 'Among the remaining 90% nonlinear neurons, less than 30% could be explained by a second-order approximation',ME,
 'Among neurons with linear R2 below 0.5, the share whose second-order approximation has R2 above 0.5 (legend).'+NLT.replace(' The tolerance is 0.05, as the paper rounds to tens of percent.','')+' Reproduced when it is below 0.30.',dep=['figs3f-mostly-nonlinear'])
add('fig3g-trigeminal-projection','Trigeminal sensory neurons project into the medulla.',
 'Results, Temperature neurons in the medulla tile temperature space, paragraph 3; Figure 3G; Video S1',
 'conversion of photo-activatable GFP (PA-GFP) in trigeminal sensory neurons revealed ramifications within the medulla',TG,
 'Converted PA-GFP axons lie within the medulla after registration to the reference brain (Methods, Photo-activatable GFP experiments). The stacks are in no deposit of the Key Resources Table; 001339 is listed only as the trigeminal dataset, whose title and description name calcium imaging alone.')
add('fig3hi-three-trigeminal-types','The trigeminal ganglion holds three temperature response types: cold adapting, the most abundant, cold (below 23 C) and hot (above 20 C).',
 'Results, Temperature neurons in the medulla tile temperature space, paragraph 3; Figures 3H, 3I and S3H',
 'The most abundant type encoded adapting cold responses while the other two types responded to temperatures below 23°C (cold) or temperatures above 20°C (hot)',TG,
 'Header, MINE and CLUSTERS, with the test correlation cutoff of 0.6 (Methods) and 0.5 (code) and cluster cutoffs C-a and C-b. Neurons are those in the anatomical mask of the ganglion (Methods); if the dataset has no mask this cannot be applied and is a deviation, as the planes also show hypothalamus. Reproduced when three clusters result, two of them more active in the cold and one in the warmth, the largest being a cold type whose response decays during a cold hold. Partially reproduced when cold and hot types are found but the number differs.',
 exp=[E('response types in the trigeminal ganglion',3,0)])
add('fig3h-hot-type-in-one-fish','The hot trigeminal type was found in only one fish, across several planes.',
 'Results, Temperature neurons in the medulla tile temperature space, paragraph 3; Figure 3H',
 'The “hot” response type was only identified in one individual fish across multiple planes',TG,
 'Number of the 10 fish with neurons in the hot cluster, and of planes in that fish. Reproduced when it is one fish and more than one plane.',dep=['fig3hi-three-trigeminal-types'],exp=[E('fish with the hot trigeminal type',1,0)])
# ---------------- Fig 4
SC='Spatial clustering metric per fish (Methods, Analysis of spatial clustering): distance to the five nearest neurons outside the group over that to the five nearest inside, divided by the same ratio after shuffling identities, on coordinates before registration. Only clustered neurons enter (code); fish with fewer than 6 neurons in a group are skipped (code), and 1,000 shuffles are used (code). The Methods use mean distances; the code uses mean inverse distances (variant). 95% bootstrap interval of the mean across fish. '
add('fig4a-cold-hot-clustered','Medulla neurons are spatially clustered by whether they respond above or below the preferred temperature.',
 'Results, Temperature neurons are spatially organized, paragraph 1; Figure 4A',
 'they were spatially clustered with respect to whether they responded preferentially above or below the preferred temperature',ME,
 SC+'Groups are the cold types (CA, C, CC, CH) and hot types (H, HC, HH). Reproduced when the interval lies above 1 for both groups; partially reproduced for one.',dep=['fig3bc-seven-medulla-types'])
add('fig4b-tg-novel-clustered','Medulla neurons are spatially clustered by whether their response type is already present in the trigeminal ganglion or is computed in the medulla.',
 'Results, Temperature neurons are spatially organized, paragraph 1; Figure 4B',
 'neurons with responses that were already encoded in sensory trigeminal neurons were closer to each other and separated from neurons with responses that were likely computed within the medulla',ME,
 SC+'Groups are CA, H and C, present in the ganglion, and HC, CC, HH and CH (code). Reproduced when the interval lies above 1 for both groups; partially reproduced for one.',dep=['fig3bc-seven-medulla-types'])
add('figs4b-prediction-of-types','MINE models with 2 s of temperature history predict the held-out response of every medulla type with a correlation of at least 0.8.',
 'Results, Temperature neurons encode behaviorally relevant features of thermal gradients, paragraph 1; Figure S4B',
 'each of these predictions generalized well with correlations of at least 0.8 in all cases',ME,
 'Header, ACTIVITY. Correlation of the prediction with the cluster average on the last 6 minutes. Reproduced when it is at least 0.8 for every type (0.795 rounds to 0.8); partially reproduced when for at least five of the seven.',dep=['fig3bc-seven-medulla-types'])
DE='Predicted type activity of each gradient fish (header, ACTIVITY), one ridge regression per fish, as the boxplots show each experiment (Figure 4C legend). Open, as Methods and code differ. (a) Methods and legend: at bout starts, 80% of trajectories to train and 20% to test as for the model, dT of the preceding bout. (b) Code: at every frame, a random 80 to 20 split of frames, dT as the smoothed derivative in C/s (SD 60 frames). The code\'s split puts neighbouring frames on both sides, so (a) is the cleaner test and the main one. '
add('fig4c-decode-temperature','Temperature can be decoded linearly from the predicted medulla activity with a median R2 above 0.9 across experiments.',
 'Results, Temperature neurons encode behaviorally relevant features of thermal gradients, paragraph 2; Figure 4C',
 'temperature could be predicted with high accuracy from neural activity, with a median R 2 value greater than 0.9 across experiments',MG,
 DE+'Reproduced when the median test R2 is above 0.9 under one reading; the other is reported.',dep=['figs4b-prediction-of-types'])
add('fig4c-decode-temperature-change','Temperature change can be decoded linearly from the predicted medulla activity with a median R2 of 0.65.',
 'Results, Temperature neurons encode behaviorally relevant features of thermal gradients, paragraph 2; Figure 4C',
 'Temperature change could be predicted with high accuracy as well (median R 2 of 0.65; Figure 4C )',MG,DE,
 exp=[E('median test R2 for temperature change',0.65,0.065)],dep=['figs4b-prediction-of-types'])
add('fig4c-decode-context','Worsening, improving or no context can be predicted from the medulla activity in 94% of cases.',
 'Results, Temperature neurons encode behaviorally relevant features of thermal gradients, paragraph 2; Figure 4C',
 'the correct context (worsening, improving, and none) could be predicted from medullary activity during gradient navigation in 94% of cases',MG,
 DE.replace('one ridge regression','one logistic regression')+'No context is a temperature within 1 C of 25 C or a change below 0.052 C (Methods); the code uses 0.0052 C/s with reading (b). Median over fish of the fraction correct on test data. The share of the most frequent class is given as the reference.',
 exp=[E('median fraction of correct context predictions',0.94,0.094)],dep=['figs4b-prediction-of-types'])
add('figs4f-sensitivity-cooling-heating','Below 22 C, cooling of less than 0.1 C/s is predicted as cooling with 95% confidence, while above 28 C heating needs at least 0.3 C/s.',
 'Results, Temperature neurons encode behaviorally relevant features of thermal gradients, paragraph 2; Figure S4F',
 'at temperatures below 22°C temperature decreases of less than 0.1°C/s were predicted to be temperature decreases with at least 95% confidence',MG,
 'As in the imaging code: data of all fish pooled, reading (b) of fig4c-decode-temperature, one ridge model of temperature change for 18 to 22 C and one for 28 to 32 C, predictions on test data in 19 bins of true change from -0.5 to 0.5 C/s, with their 2.5 and 97.5 percentiles. The threshold is the center of the smallest bin of cooling whose upper percentile is below zero, and of heating whose lower percentile is above zero. Reproduced when the first is at most 0.1 and the second within one bin width (0.053 C/s) of 0.3; partially reproduced when the cooling threshold is the smaller but a value is off.',
 dep=['figs4b-prediction-of-types'])
add('fig4d-types-tile-gradient','Predicted activity of the seven types separates positions and swim directions in the gradient.',
 'Results, Temperature neurons encode behaviorally relevant features of thermal gradients, paragraph 3; Figures 4D and S4G to S4M',
 'when analyzing neural responses according to gradient temperature and movement direction, which showed a clear segregation across response types',MG,
 'Per fish mean activity of each type (average of the bout start and 0.5 and 1 s before, code) by temperature and DIRECTION as for Figure 1 (header, BINS2). Reproduced when, in the medians over fish, CA, CC and C peak at or below 22 C and H, HH and HC at or above 28 C, CH peaks at or below 24 C, CC, CA and HC are higher for decreasing and CH and HH for increasing temperatures at their peak, the difference being significant (corrected p below 0.05) for these five. The peaks and directions are read from Figures S4G to S4M. Partially reproduced when at least five of the seven types fit.',
 stat=[S('Wilcoxon rank-sum test',0.001,'<','increasing against decreasing, bins marked *** in Figures S4G to S4M',None,NF)],dep=['figs4b-prediction-of-types'])
# ---------------- Fig 5
MO='Navigation model fit (header, MODEL). '
add('figs5a-features-decodable','Linear models can read temperature, distance to the preference, temperature change and its absolute value from the medulla response types.',
 'Results, A stimulus-controlled Markov model reveals structure of temperature gradient navigation, paragraph 1; Figure S5A',
 'Linear models relating medullary activity to these stimulus features support this reasoning',ME,
 'Linear regression of each feature of the imaging stimulus on the seven cluster averages, temperature change over 1 s (Methods, Activity based prediction on imaging data), 80% of time points to train and 20% to test. The split is random by time point in the code; the Methods do not say, so a contiguous split is a second reading. Figure S5A shows test R2 of about 0.90, 0.69, 0.61 and 0.42. Reproduced when all four are positive and within 0.1 of these values, the precision of reading the figure; partially reproduced when all four are above 0.2.',dep=['fig3bc-seven-medulla-types'])
add('fig5b-interaction-parameter','In the transition from general to reversal mode, the parameter for the interaction of temperature and temperature change is above zero, while the 95% interval of the temperature parameter includes zero.',
 'Results, A stimulus-controlled Markov model reveals structure of temperature gradient navigation, paragraph 3; Figure 5B',
 'the parameter for the interaction of the current temperature and the change in temperature during the previous bout was significantly greater than 0',GR,
 MO+'Central 95% interval of the 4,000 draws (legend). Reproduced when the interval of T dT lies above zero and that of T includes zero; partially reproduced when only the first holds.')
add('fig5c-parameter-correlation','The parameters for T and T|dT| are anticorrelated (r = -0.69) while the inputs themselves are only weakly related (r = 0.14).',
 'Results, A stimulus-controlled Markov model reveals structure of temperature gradient navigation, paragraph 3; Figures 5C and S5B',
 'were anticorrelated ( r = - 0.69 ) ( Figure 5C ) whereas the corresponding inputs were only weakly related ( r = 0.14 )',GR,
 MO+'Correlation over posterior draws of the general to reversal coefficients. For the inputs of the training data, temperature is open: (a) in C, as the axes of Figure S5B and the code have it; (b) minus 25 C, as the model uses. Reproduced when the parameter correlation and, under one reading, the input correlation are within tolerance; partially reproduced when the first is. The tolerance of 0.05 for the inputs is wider than 10%, which would be below the effect of a small change in bout detection.',
 exp=[E('correlation of the T and T|dT| parameters',-0.69,0.069),E('correlation of the T and T|dT| inputs',0.14,0.05)],dep=['fig5b-interaction-parameter'])
add('figs5c-emission-models','Emission models driven by stimulus and history predict held-out turns, displacements and interbout intervals better than chance models in every swim mode.',
 'Results, A stimulus-controlled Markov model reveals structure of temperature gradient navigation, paragraph 4; Figure S5C',
 'the log-likelihood of fitted emission models surpassed that of the chance model',GR,
 'Header, EMISSION and MODEL (split). Chance is the same distribution fit to all training data of the mode without inputs (Methods). Mean log-likelihood per bout on test data over 100 posterior draws, minus chance. Reproduced when positive for all nine combinations of quantity and mode; partially reproduced when for at least six.')
add('fig5d-transitions-stimulus-controlled','Stimulus-controlled transitions predict held-out swim modes better than constant transitions, and the largest gain is from independent modes to constant transitions.',
 'Results, A stimulus-controlled Markov model reveals structure of temperature gradient navigation, paragraph 4; Figure 5D',
 'the log-likelihood improved significantly ( p < 0.001 , Wilcoxon rank sum test across 100 draws from the posterior) for the stimulus-controlled model',GR,
 MO+'Log-likelihood of the test modes under the chance model (mode frequencies of the training set), the Constant model and the stimulus model, over transitions within trajectories (Methods), 100 posterior draws. Reproduced when the order is chance < constant < stimulus, the first step is the larger, and the rank-sum test of the last two has p below 0.001. As draws are not independent data, the gain per transition is reported too.',
 stat=[S('Wilcoxon rank sum test',0.001,'<','stimulus-controlled against constant transitions',n='100 draws from the posterior')])
GD='Quantities over a grid of 18 to 32 C and dT from -0.1 to 0.1 C, averaged over 100 posterior draws (swim_mode_ll_test_prefit.py); contrast is the value at a negative dT over that at the same positive dT (Methods). The dT at which the text reads the contrast is not given: (a) the largest, 0.1 C; (b) the mean over all dT of the grid. Cold is 18 to 22 C and hot 28 to 32 C, the avoided ranges of the Results. '
add('fig5e-reversal-contrast','The model predicts that reversals in the cold are about 2 times more likely after temperature decreases than after increases, and that the relative enhancement by heating above the preference is considerably weaker.',
 'Results, A stimulus-controlled Markov model reveals structure of temperature gradient navigation, paragraph 5; Figure 5E',
 'In the cold, reversals were predicted to be enhanced around 2-fold when fish experienced decreases in temperature compared with increases',GR,
 MO+GD+'Reversal initiation is p(G)p(G to R) + p(P)p(P to R). Reproduced when, under one reading, the mean contrast in the cold is within tolerance and the inverse contrast in the hot range is above 1 and smaller. Partially reproduced when the cold contrast is above 1 and larger than the inverse hot one but off in size. The tolerance of 0.5 is for "around 2-fold".',
 exp=[E('reversal initiation, decreasing over increasing, in the cold',2,0.5)],dep=['fig5b-interaction-parameter'])
add('fig5f-persistence-contrast','The model predicts persistent trajectories 1.5 times longer for cooling than for heating below the preference, with a lower contrast above it.',
 'Results, A stimulus-controlled Markov model reveals structure of temperature gradient navigation, paragraph 5; Figure 5F',
 'The length of persistent trajectories was predicted to be 1.5-times longer for cooling stimuli below the preference compared with heating stimuli',GR,
 MO+GD+'Expected length is 1/(1 - p(P to P)). The sentence as printed is opposite to Figure 2F and to the paper\'s own account, where persistence in the cold is longer for heating; the figure was not seen. The claim is tested as printed. Reproduced when the contrast in the cold is within tolerance and that in the hot range is closer to 1. Partially reproduced when the size holds with the direction reversed (heating over cooling), which would point to a misprint, and the hot contrast is closer to 1. The author should record the disagreement within the paper.',
 exp=[E('expected persistence length, cooling over heating, below the preference',1.5,0.15)],dep=['fig5b-interaction-parameter'])
add('fig5g-general-mode','The model predicts nearly half of swims in the general mode above 28 C, while temperature changes suppress this mode at lower temperatures.',
 'Results, A stimulus-controlled Markov model reveals structure of temperature gradient navigation, paragraph 5; Figure 5G',
 'Above 28°C nearly half of the swims were predicted to be in the general mode, while temperature changes across the previous bout suppressed this mode for lower temperatures',GR,
 MO+GD.split(';')[0]+'. Steady-state probability of the general mode from the transition matrix to the power 100 (Methods). Reproduced when its mean over 28 to 32 C and all dT is 0.4 to 0.5 and, at every temperature of the grid below 25 C, it is lower at dT of -0.1 and 0.1 C than at 0. "Nearly half" is read as 0.4 to 0.5. Partially reproduced when one part holds.',dep=['fig5b-interaction-parameter'])
add('fig5hi-turn-emissions','The persistent mode is dominated by straight swims and small turns and the reversal mode by large turns, whose direction follows that of the previous turn.',
 'Results, A stimulus-controlled Markov model reveals structure of temperature gradient navigation, paragraph 6; Figures 5H and 5I',
 'The persistent mode was dominated by straight swims with smaller angle turns ( Figure 5H ), while reversals were dominated by large-angle turns',GR,
 'Header, EMISSION, turn model of each mode. Inputs for the comparison are open, as the legend gives only the previous turn (left, straight, right); the training mean of T and dT is used and the previous turn is plus or minus 30 degrees, both standard choices, with the average over the observed inputs shown. Reproduced when the straight component has more weight in the persistent than in the reversal mode, the mean absolute angle is larger in the reversal mode, and in the reversal mode a turn in the direction of the previous one is more likely than the opposite, with a 95% posterior interval of the difference above zero. Partially reproduced when two of the three hold.')
add('fig5jk-displacement-emissions','Displacements depend little on swim mode and strongly on the displacement of the previous bout.',
 'Results, A stimulus-controlled Markov model reveals structure of temperature gradient navigation, paragraph 6; Figures 5J and 5K',
 'Displacements were largely independent of swim mode but strongly influenced by the displacement of the previous swim bout',GR,
 'Header, EMISSION, displacement model of the persistent and reversal modes, mean displacement after a previous one of 0.5, 2 and 4 mm (legend) at the training mean of T and dT. Reproduced when in both modes the mean rises over the three values with 95% posterior intervals of 0.5 and 4 mm apart, and at each value the modes differ by less than half of the change from 0.5 to 4 mm. That bound for "largely independent" is a choice made here.')
# ---------------- Fig 6
SI='Simulations with the fitted model (header, MODEL, EMISSION, SIMULATION), 200 per model and gradient, and their KL divergence from the fish (header, KL). Constant is the model with fixed transitions and the same emission models. '
BT=' Tests as in simulation_compare.py, a permutation of simulations between models and a bootstrap of simulations against the fixed divergence of a uniform distribution. The values printed in the figure were not read.'
add('fig6bd-hot-avoidance','Constant transition probabilities already give clear hot avoidance, and stimulus-controlled transitions improve it, reducing the KL divergence.',
 'Results, Behavioral modes are critical for cold avoidance, paragraph 2; Figures 6B and 6D',
 'Including stimulus-controlled transition probabilities further improved hot avoidance, significantly reducing the KL divergence with the true fish distribution',GR,
 SI+'Hot regime. Reproduced when the Constant model has a lower divergence than the uniform distribution and the stimulus model a lower one than the Constant model with p below 0.05. Partially reproduced when only the first holds.'+BT,
 stat=[S('bootstrap hypothesis test',0.05,'<','stimulus-controlled against constant model; the legend also defines *** for p < 0.001, and which mark is on this comparison was not read',n='200 simulations each')])
add('fig6c-constant-fails-cold','With constant transition probabilities simulated fish accumulate in the cold, with a KL divergence greater than that of a uniform distribution.',
 'Results, Behavioral modes are critical for cold avoidance, paragraph 2; Figures 6C and 6D',
 'the Constant model led to accumulation at cold temperatures and hence a KL divergence that was greater than the KL divergence of a uniform distribution',GR,
 SI+'Cold regime. Reproduced when the divergence of the Constant model exceeds the uniform one and its occupancy is higher in 18.5 to 22 C than in 22 to 25.5 C, the two halves of the range used for KL. Partially reproduced when one of the two holds.')
add('fig6c-stimulus-gives-cold-avoidance','Stimulus-controlled transitions produce cold avoidance, with a lower KL divergence than both the Constant model and a uniform distribution.',
 'Results, Behavioral modes are critical for cold avoidance, paragraph 2; Figures 6C and 6D',
 'led to cold avoidance ( Figure 6C ) with a significant reduction of the KL divergence compared with both the Constant model and a uniform distribution within the gradient',GR,
 SI+'Cold regime. Reproduced when the stimulus model has a lower divergence than both, each with p below 0.05; partially reproduced when lower than the Constant model only.'+BT,
 stat=[S('bootstrap hypothesis test',0.05,'<','stimulus-controlled model against constant model and uniform; the legend also defines *** for p < 0.001, and which mark is on each comparison was not read',n='200 simulations each')],dep=['fig6c-constant-fails-cold'])
add('figs6a-d-simulated-kinematics','In simulations over 18 to 32 C, swim kinematics depend on temperature and direction as in the fish: with temperature displacement and turn magnitude rise and IBI falls, and turns are larger in worsening context.',
 'Results, Behavioral modes are critical for cold avoidance, paragraph 2; Figures S6A to S6D',
 'the modulation of swim kinematics by gradient position and movement direction in the simulations closely matched the corresponding observations of fish',GR,
 'Stimulus model in the full gradient (18 to 32 C, length 2562 pixels), 200 simulations, bouts at least 4 mm from the edge, 13 bins of 1 C centred on 19 to 31 C, turns above 5 degrees, direction by a Prev dT beyond 0.052 C (Methods; simulation_compare.py). Reproduced when displacement and turn magnitude are higher and IBI lower at 31 than at 19 C, turns are larger after cooling with corrected p below 0.05 in at least one bin at or below 22 C, and larger after heating in at least one bin at or above 26 C (rank-sum across simulations times 13 bins; Figure S6D marks 19, 20, 26 and 30 C). Partially reproduced when the temperature trends hold but the direction effect holds on one side at most.',
 stat=[S('Wilcoxon rank-sum test',0.001,'<','turn magnitude, decreasing against increasing, 19 and 20 C bins of Figure S6D','Bonferroni','200 simulations'),S('Wilcoxon rank-sum test',0.01,'<','turn magnitude, increasing against decreasing, 26 and 30 C bins of Figure S6D','Bonferroni','200 simulations')])
add('figs6e-simulated-turn-correlation','In the simulations the correlation of successive turns does not depend on whether temperature was increasing or decreasing, unlike in the fish.',
 'Results, Behavioral modes are critical for cold avoidance, paragraph 2; Figure S6E',
 'with the exception of autocorrelations of successive turns ( Figure S6E vs. Figure 2B )',GR,
 'A claim of absence. Correlation per simulation of successive turn angles, both above 5 degrees, in 2 C bins centred on 20 to 30 C, by direction (simulation_compare.py); rank-sum test across simulations times 6 bins (legend). Reproduced when no bin has corrected p below 0.05, not reproduced when any does. The fish values of fig2b-turn-autocorrelation are shown beside them.',
 stat=[S('Wilcoxon rank-sum test',0.05,'>','increasing against decreasing, all bins (printed as at or above 0.05)','Bonferroni','200 simulations')],dep=['figs6a-d-simulated-kinematics','fig2b-turn-autocorrelation'])
add('figs6f-simulated-preference','Simulated over the whole range from 18 to 32 C, the Navigation model prefers temperatures between 22 and 26 C.',
 'Discussion, Limitations of the study, paragraph 1; Figure S6F',
 'suggested a preference between 22°C and 26°C',GR,
 'Occupancy of the simulations of figs6a-d-simulated-kinematics in 49 bins from 18.5 to 31.5 C (simulation_compare.py). Reproduced when the peak lies in 22 to 26 C and the mean occupancy there is above that of the ranges on either side; partially reproduced when only the peak does.',dep=['figs6a-d-simulated-kinematics'])
# ---------------- Fig 7
A7='Transition probabilities of the fitted model along the imaging stimulus, with dT as the change over 1 s, averaged over 100 posterior draws and smoothed with SD 5 samples (code). Reversal initiation, p(P to P) and p(G) as in the Methods, logit transformed. Linear regression on the seven standardised cluster averages, 80% of time points to train and 20% to test, split at random by time point in the code. The Methods do not say how it is split, so a contiguous split is a second reading. '
D7=['fig3bc-seven-medulla-types','fig5b-interaction-parameter']
add('fig7a-persistence-best-predicted','Medulla response types predict the probability of maintaining persistent swimming best, explaining 78% of its variance on held-out data.',
 'Results, Medulla temperature neurons predict Navigation model features, paragraph 1; Figure 7A, middle',
 'The maintenance of persistent aligned swimming was best predicted, with the model explaining 78% of the variance in the probability on held-out test data',MG,
 A7+'Reproduced when, under one reading, the R2 is within tolerance and the highest of the three; partially reproduced when it is the highest only.',exp=[E('test R2, maintenance of persistence',0.78,0.078)],dep=D7)
add('fig7a-general-least-predicted','The probability of the general mode is predicted least well, with less than 50% of its variance explained.',
 'Results, Medulla temperature neurons predict Navigation model features, paragraph 1; Figure 7A, bottom',
 'The probability of occupying the general mode was least well predicted with less than 50% of variance explained',MG,
 A7+'Reproduced when, under one reading, its R2 is below 0.5 and the lowest of the three; partially reproduced when one of the two holds.',dep=D7)
add('fig7b-types-beat-stimulus','For all three probabilities, response types give better predictions than the temperature stimulus itself.',
 'Results, Medulla temperature neurons predict Navigation model features, paragraph 1; Figure 7B',
 'in all cases, a model based on medullary response types performed better than a model based on the stimulus itself',MG,
 A7+'The stimulus model is a linear regression on temperature alone in the code; the paper says "temperature stimulus", so a model on temperature and temperature change is a second reading. Reproduced when the type model has the higher test R2 for all three under both; partially reproduced when for all three under the code\'s reading only, or for two.',dep=D7)
B7=' Coefficients with 95% bootstrap intervals over every 50th time point, 10,000 resamples (code). The Methods fit logit probabilities while the code bootstraps the untransformed ones (variant). '
add('fig7c-reversal-weights','Cold and cooling, and hot and heating neurons, which signal worsening context, most strongly increase the predicted probability of entering a reversal; hot and cooling neurons increase it too.',
 'Results, Medulla temperature neurons predict Navigation model features, paragraph 2; Figure 7C, top',
 'The probability to enter the reversal mode was most strongly enhanced by activity in “cold and cooling” as well as “hot and heating” neurons',MG,
 A7+B7+'Reproduced when CC and HH have the two largest coefficients and those of CC, HH and HC have intervals above zero. Partially reproduced when CC and HH are both above zero but not the two largest, or HC is not above zero.',dep=D7)
add('fig7c-persistence-weights','Cold and heating neurons most strongly increase the predicted maintenance of persistent swims; cold neurons increase it and hot neurons reduce it.',
 'Results, Medulla temperature neurons predict Navigation model features, paragraph 2; Figure 7C, middle',
 'The maintenance of persistently aligned swims was predicted to be most strongly enhanced by activity in “cold and heating” neurons',MG,
 A7+B7+'Reproduced when CH has the largest coefficient, that of C is above and that of H below zero, all with intervals that exclude zero. Partially reproduced when two of the three hold.',dep=D7)
add('fig7c-general-weights','Hot neurons increase the predicted probability of the general mode, while neurons signaling temperature change overall reduce it.',
 'Results, Medulla temperature neurons predict Navigation model features, paragraph 2; Figure 7C, bottom',
 'The general swim-mode probability was predicted to be enhanced by activity in hot neurons',MG,
 A7+B7+'"Overall" is not defined: the change-signaling types are HC, CC, HH and CH, and CA is a possible fifth (Discussion, three such types in the cold and two in the warmth). Reproduced when the coefficient of H is above zero with an interval that excludes it and the mean coefficient of the change types is below zero with and without CA. Partially reproduced when one part holds.',dep=D7)

ids={c['id'] for c in C}; assert len(ids)==len(C)
for c in C:
    for d in c.get('depends_on',[]): assert d in ids,(c['id'],d)
class D(yaml.SafeDumper):
    def ignore_aliases(self,d): return True
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,indentless)
class L(list):pass
D.add_representer(L,lambda dd,x:dd.represent_sequence('tag:yaml.org,2002:seq',x,flow_style=True))
def rep(dd,s): return dd.represent_scalar('tag:yaml.org,2002:str',s,style=None)
order=['id','statement','source','quote','inferred','statistics','datasets','depends_on','expected','criterion']
out=[]
for c in C:
    c={k:c[k] for k in order if k in c}; c['datasets']=L(c['datasets']); out.append(c)
body=yaml.dump(dict(schema_version=2,paper='doi:10.1016/j.cub.2025.09.053',claims=out),Dumper=D,sort_keys=False,allow_unicode=True,width=100)
txt=HEADER+body
import re
assert '—' not in txt and not re.search(r'\brather\b',txt)
open(OUT,'w').write(txt)
from collections import Counter
print(len(C),Counter(k for c in out for k in c))
PYEOF
python /tmp/claude-1001/scr/gen.py && python tools/claims_check.py claims/balakrishnan-2025.yaml paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > /tmp/claude-1001/scr/fix.py <<'E'
p='/tmp/claude-1001/scr/gen.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("The code sets no maximum length here; the 10 bout limit of the Methods is a second reading. A claim","The code sets no maximum length here, while the Methods limit a reversal maneuver to 10 bouts; the one whose counts agree better with the legend (2,843 and 2,426 reversals) is used for the outcome and the other is shown. A claim")
r(" Not reproduced when a bin is significant under the code\\'s reading, which the legend counts support or not (2,843 and 2,426 reversals)."," Partially reproduced when no bin is significant but an average is outside that range. Not reproduced when a bin is significant.")
r("# clustering cutoff (above).","# clustering cutoff (above); uniform fish per bin, 30 to 40 in the legends but 13 to 44 in Table S1.")
r("one ridge regression per fish, as","one ridge regression per fish with the penalty set by leave-one-out cross-validation (Methods), as")
open(p,'w').write(s)
E
python /tmp/claude-1001/scr/fix.py && python /tmp/claude-1001/scr/gen.py && python tools/claims_check.py claims/balakrishnan-2025.yaml paper/*.txt
git status --short; awk 'length>104' claims/balakrishnan-2025.yaml | head; grep -c '—' claims/balakrishnan-2025.yaml
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/balakrishnan-2025.yaml'))
print({type(x) for c in d['claims'] for x in c['datasets']}, sorted({x for c in d['claims'] for x in c['datasets']}))
for c in d['claims']:
    if c['id'] in('figs2c-reversal-length','fig4c-decode-context','figs3g-higher-order','fig5g-general-mode','fig1h-turns-larger-when-cooling-in-cold'): print(yaml.safe_dump(c,sort_keys=False,width=140))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python - <<'E'
p='/tmp/claude-1001/scr/gen.py'; s=open(p).read()
a=".replace('one ridge regression','one logistic regression')"
assert s.count(a)==1
s=s.replace(a,a+".replace('leave-one-out cross-validation (Methods)','cross-validation (code)')")
open(p,'w').write(s)
E
python /tmp/claude-1001/scr/gen.py && python tools/claims_check.py claims/balakrishnan-2025.yaml paper/*.txt; rm -rf /tmp/claude-1001/code /tmp/claude-1001/v /tmp/claude-1001/img; git diff --stat; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/balakrishnan-2025.yaml` with 78 claims. The quote checker reports 0 problems, and nothing is committed.

## Text read
- **Paper:** the version of record (PMC12579867, JATS text), including Methods and all legends.
- **Supplement:** Figures S1 to S6 and Table S1, with the figures viewed in the PDF.
- **Code:** all four linked repositories, with three commits (`c9aa629`, `47c9ac0`, `f8d6df3`) and the simulation repository's `a000007` recorded in the header.
- **Archive:** title and description of five of the 14 datasets (000697, 000707, 000708, 001337, 001339). I opened no data files.

## Counts
| Item | Claims |
|---|---|
| Total | 78 |
| With a quote | 76 |
| With an `inferred` note (Table S1 counts) | 2 |
| With statistics | 16 (17 values) |
| With expected values | 23 |
| With a criterion | 78 |

Every claim has `datasets:`, and all are `data: dataset` by default. The paper's Zenodo deposits are derived from the same recordings, so the header names them only as possible variants.

## Details left open, with readings named
- **Bout end threshold:** 0.1 mm/s² as printed, or the code's rule. The reading that better matches the Table S1 bout counts is used throughout.
- **Cold-regime fish:** 72 in the legends, 67 passing the filter in Table S1.
- **Clustering cutoff:** r = 0.5 in the Methods, or 0.71 in the code and in Figures S3C and S3I.
- **Trigeminal test correlation cutoff:** 0.6 in the Methods, 0.5 in the code.
- **Decoding in Figure 4C:** per bout with a trajectory split, or per frame with a random split.
- **Imaging regressions (Figures 7 and S5A):** random or contiguous split. For Figure 7B, the stimulus model uses temperature alone or temperature plus its change.
- **Reversals:** maximum length, handedness measure, and how the 2-fold and 6-fold changes are taken.
- **Others:** the temperature change at which the Figure 5E and 5F contrasts are read, the KL averaging, the turn cutoff in Figure 1E, and which segmented units are counted.

Where the paper gives no test or defines no term ("often", "barely", "largely independent"), I set a bound. Most are labelled in the criterion as a choice made here, but the second reader should check these first.

## Inconsistencies in the paper
- The Results say predicted persistence in the cold is 1.5 times longer for cooling, the opposite of Figure 2F. The claim tests the sentence as printed.
- The Figure 1H legend prints "* p ≥ 0.05", where "<" must be meant.
- Figure 2F names a rank-sum test, but the code runs a permutation test.
- The legends give 30 to 40 uniform-temperature fish per bin, but Table S1 gives 13 to 44 passing.

## Missing
- **Main figure images (1 to 7):** these were not supplied. The significance marks in Figures 1H, 2A, 2B, 2F, 2G and 6D, and the KL values in Figure 6, are therefore recorded as not read.
- **Photo-activatable GFP stacks (Figure 3G):** these are in no deposit the paper lists. The claim is attached to 001339 as the nearest dataset and will probably be blocked.
- **Video S1:** not seen.

## End of run

43 turns, 7 minutes, $3.84 at API prices, result: success.
